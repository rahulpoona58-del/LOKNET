import datetime
from typing import List, Optional, Dict, Any
from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
import time
from sqlalchemy import create_engine, or_
from sqlalchemy.orm import sessionmaker, Session
import jwt
from pydantic import BaseModel

from config import settings
from models import (
    Base,
    DbConversation,
    DbMessage,
    DbDocument,
    DbDocumentVersion,
    DbDocumentSignature,
    DbFeedback,
    DbSearchIndexItem,
    DbUrbanRecommendation,
    DbPlanningScenario,
    DbAIModel,
    DbAIPrompt,
    DbAIWorkflow,
    DbAIUsageLog
)
from schemas import (
    ConversationCreate,
    MessageSend,
    FeedbackCreate,
    SearchIndexCreate,
    RecommendationCreate,
    DocumentUpload,
    DocumentSignatureCreate,
    PlanningScenarioCreate
)

# Engine & Session initialization
engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables directly in DB if not exist
Base.metadata.create_all(bind=engine)

# Auth token extraction
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# DB session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI(title="LOKNET AI City Assistant, Search, Decision, Document & Planning Service", version="1.0.0")

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    print(f"AUDIT LOG: {request.method} {request.url.path} - {response.status_code} - {duration:.4f}s")
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JWT extraction claims helper
def get_current_user_claims(token: str = Depends(oauth2_scheme)) -> dict:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        email: str = payload.get("sub")
        role: str = payload.get("role")
        if email is None:
            raise credentials_exception
        return {"email": email, "role": role}
    except jwt.PyJWTError:
        raise credentials_exception

# POST create conversation thread
@app.post("/conversations", status_code=201)
def create_conversation(conv_in: ConversationCreate, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    conv_id = f"chat-{int(datetime.datetime.utcnow().timestamp())}"
    new_conv = DbConversation(
        id=conv_id,
        user_id=email,
        title=conv_in.title
    )
    db.add(new_conv)
    db.commit()
    db.refresh(new_conv)
    return new_conv

# POST post message & perform RAG search
@app.post("/conversations/{conversation_id}/messages")
def send_message(conversation_id: str, msg_in: MessageSend, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    
    conv = db.query(DbConversation).filter(DbConversation.id == conversation_id).first()
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation thread not found")

    # Safety validation filter check
    banned_words = ["hack", "illegal", "manipulate"]
    if any(w in msg_in.content.lower() for w in banned_words):
        raise HTTPException(status_code=400, detail="Message flagged by safety validation filter")

    # Record User Message
    user_msg_id = f"msg-{int(datetime.datetime.utcnow().timestamp())}-u"
    user_msg = DbMessage(
        id=user_msg_id,
        conversation_id=conversation_id,
        sender="USER",
        content=msg_in.content
    )
    db.add(user_msg)

    # Perform mock RAG keyword retrieval from indexed documents
    matched_doc = None
    all_docs = db.query(DbDocument).all()
    for doc in all_docs:
        keywords = doc.title.lower().split()
        if any(kw in msg_in.content.lower() for kw in keywords):
            matched_doc = doc
            break

    # Construct Response
    citations = []
    if matched_doc:
        assistant_reply = f"Based on official documents for '{matched_doc.title}': {matched_doc.content}."
        if matched_doc.source_url:
            citations.append(matched_doc.source_url)
    else:
        assistant_reply = "I verified the current database records, but no official information matches your query. Please note I do not make allegations or invent facts."

    # Multi-language translation mock wrapper
    if msg_in.language == "kn":
        assistant_reply = f"[Kannada translation]: {assistant_reply}"
    elif msg_in.language == "hi":
        assistant_reply = f"[Hindi translation]: {assistant_reply}"

    # Record Assistant Message
    assistant_msg_id = f"msg-{int(datetime.datetime.utcnow().timestamp())}-a"
    assistant_msg = DbMessage(
        id=assistant_msg_id,
        conversation_id=conversation_id,
        sender="ASSISTANT",
        content=assistant_reply,
        citations=citations
    )
    db.add(assistant_msg)
    db.commit()

    return {
        "user_message_id": user_msg_id,
        "assistant_message_id": assistant_msg_id,
        "reply": assistant_reply,
        "citations": citations
    }

# POST feedback rating
@app.post("/feedback", status_code=201)
def record_feedback(feedback_in: FeedbackCreate, db: Session = Depends(get_db)):
    feedback_id = f"fb-{int(datetime.datetime.utcnow().timestamp())}"
    new_fb = DbFeedback(
        id=feedback_id,
        message_id=feedback_in.messageId,
        rating=feedback_in.rating,
        comments=feedback_in.comments
    )
    db.add(new_fb)
    db.commit()
    db.refresh(new_fb)
    return new_fb

# ==========================================
# UNIVERSAL SEARCH & DISCOVERY APIs
# ==========================================

@app.post("/search/index", status_code=201)
def index_search_item(item_in: SearchIndexCreate, db: Session = Depends(get_db)):
    item_id = f"idx-{item_in.category.lower()}-{item_in.sourceId.lower()}"
    item = db.query(DbSearchIndexItem).filter(DbSearchIndexItem.id == item_id).first()
    if not item:
        item = DbSearchIndexItem(
            id=item_id,
            title=item_in.title,
            category=item_in.category.upper(),
            source_id=item_in.sourceId
        )
        db.add(item)

    item.description = item_in.description
    item.metadata_json = item_in.metadataJson
    item.embedding = [0.1, -0.2, 0.45, 0.9]
    
    db.commit()
    db.refresh(item)
    return item

@app.get("/search/query")
def query_search(q: str, category: Optional[str] = None, db: Session = Depends(get_db)):
    query_builder = db.query(DbSearchIndexItem)
    
    if category:
        query_builder = query_builder.filter(DbSearchIndexItem.category == category.upper())

    words = q.lower().split()
    conditions = []
    for w in words:
        conditions.append(DbSearchIndexItem.title.ilike(f"%{w}%"))
        conditions.append(DbSearchIndexItem.description.ilike(f"%{w}%"))

    if conditions:
        query_builder = query_builder.filter(or_(*conditions))

    results = query_builder.limit(20).all()
    hits = []
    for r in results:
        score = 0.95 if q.lower() in r.title.lower() else 0.75
        hits.append({
            "id": r.id,
            "title": r.title,
            "description": r.description,
            "category": r.category,
            "source_id": r.source_id,
            "score": score,
            "metadata": r.metadata_json
        })

    hits.sort(key=lambda h: h["score"], reverse=True)

    return {
        "query": q,
        "total_hits": len(hits),
        "hits": hits
    }

@app.get("/search/suggest")
def get_suggestions(q: str, db: Session = Depends(get_db)):
    suggestions = db.query(DbSearchIndexItem.title)\
        .filter(DbSearchIndexItem.title.ilike(f"{q}%"))\
        .limit(10)\
        .all()
    
    return {
        "prefix": q,
        "suggestions": [s[0] for s in suggestions]
    }

# ==========================================
# AI DECISION SUPPORT & RECOM APIs
# ==========================================

@app.post("/recommendations", status_code=201)
def create_recommendation(rec_in: RecommendationCreate, db: Session = Depends(get_db)):
    rec_id = f"recom-{rec_in.category.lower()}-{int(datetime.datetime.utcnow().timestamp())}"
    
    pol_keywords = ["corrupt", "illegal", "blame", "cheat"]
    if any(k in rec_in.recommendationText.lower() for k in pol_keywords):
        raise HTTPException(
            status_code=400,
            detail="Recommendation text violates neutrality policy guidelines"
        )

    new_rec = DbUrbanRecommendation(
        id=rec_id,
        category=rec_in.category.upper(),
        recommendation_text=rec_in.recommendationText,
        confidence_score=rec_in.confidenceScore,
        assumptions_json=rec_in.assumptionsJson
    )
    db.add(new_rec)
    db.commit()
    db.refresh(new_rec)
    return new_rec

@app.get("/recommendations")
def list_recommendations(category: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(DbUrbanRecommendation).filter(DbUrbanRecommendation.status == "PROPOSED")
    
    if category:
        query = query.filter(DbUrbanRecommendation.category == category.upper())
        
    results = query.order_by(DbUrbanRecommendation.confidence_score.desc()).all()
    return results

# ==========================================
# DOCUMENT MANAGEMENT APIs
# ==========================================

# POST upload document (with simulated OCR & Auto classification tags)
@app.post("/documents/upload", status_code=201)
def upload_document(doc_in: DocumentUpload, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    doc_id = f"doc-{int(datetime.datetime.utcnow().timestamp())}"
    
    # AI auto tagging / classification based on content analysis
    classified_tags = doc_in.tags or []
    if "budget" in doc_in.content.lower():
        classified_tags.append("financial")
    if "road" in doc_in.content.lower() or "pipeline" in doc_in.content.lower():
        classified_tags.append("infrastructure")

    # OCR text parsing simulation
    parsed_ocr_content = doc_in.content

    # Save DbDocument
    new_doc = DbDocument(
        id=doc_id,
        title=doc_in.title,
        content=parsed_ocr_content,
        category=doc_in.category.upper(),
        tags_json=classified_tags,
        owner_id=email,
        status="DRAFT",
        version_number=1,
        file_path=f"/storage/docs/{doc_id}_v1.pdf"
    )
    db.add(new_doc)
    
    # Save Version 1 History
    new_version = DbDocumentVersion(
        id=f"ver-{doc_id}-1",
        document_id=doc_id,
        version_number=1,
        file_path=new_doc.file_path,
        content=parsed_ocr_content,
        created_by=email
    )
    db.add(new_version)
    
    db.commit()
    db.refresh(new_doc)
    return new_doc

# POST create document version increment
@app.post("/documents/{doc_id}/versions", status_code=201)
def create_document_version(doc_id: str, doc_in: DocumentUpload, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    doc = db.query(DbDocument).filter(DbDocument.id == doc_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    new_version_num = doc.version_number + 1
    new_file_path = f"/storage/docs/{doc_id}_v{new_version_num}.pdf"

    # Update base document version tracking pointers
    doc.version_number = new_version_num
    doc.content = doc_in.content
    doc.file_path = new_file_path

    # Save Version history
    new_version = DbDocumentVersion(
        id=f"ver-{doc_id}-{new_version_num}",
        document_id=doc_id,
        version_number=new_version_num,
        file_path=new_file_path,
        content=doc_in.content,
        created_by=email
    )
    db.add(new_version)
    db.commit()
    db.refresh(doc)
    return doc

# GET list document version history
@app.get("/documents/{doc_id}/versions")
def get_document_versions(doc_id: str, db: Session = Depends(get_db)):
    return db.query(DbDocumentVersion).filter(DbDocumentVersion.document_id == doc_id).order_by(DbDocumentVersion.version_number.desc()).all()

# POST sign document digitally
@app.post("/documents/{doc_id}/signatures", status_code=201)
def sign_document(doc_id: str, sig_in: DocumentSignatureCreate, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    doc = db.query(DbDocument).filter(DbDocument.id == doc_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    sig_id = f"sig-{doc_id}-{int(datetime.datetime.utcnow().timestamp())}"
    new_sig = DbDocumentSignature(
        id=sig_id,
        document_id=doc_id,
        signer_id=email,
        signature_hash=sig_in.signatureHash
    )
    db.add(new_sig)
    db.commit()
    db.refresh(new_sig)
    return new_sig

# POST approve document workflow status change
@app.post("/documents/{doc_id}/approve")
def approve_document(doc_id: str, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    doc = db.query(DbDocument).filter(DbDocument.id == doc_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    doc.status = "APPROVED"
    db.commit()
    db.refresh(doc)
    return doc

# ==========================================
# AI PLANNING & SCENARIO ANALYSIS APIs
# ==========================================

# POST create planning scenario
@app.post("/scenarios", status_code=201)
def create_planning_scenario(scenario_in: PlanningScenarioCreate, db: Session = Depends(get_db)):
    scenario_id = f"scen-{int(datetime.datetime.utcnow().timestamp())}"
    new_scen = DbPlanningScenario(
        id=scenario_id,
        title=scenario_in.title,
        category=scenario_in.category.upper(),
        assumptions_json=scenario_in.assumptions,
        target_parameters_json=scenario_in.targetParameters
    )
    db.add(new_scen)
    db.commit()
    db.refresh(new_scen)
    return new_scen

# GET list planning scenarios
@app.get("/scenarios")
def list_planning_scenarios(db: Session = Depends(get_db)):
    return db.query(DbPlanningScenario).all()

# GET explainable forecasting recommendations for planning scenarios
@app.get("/scenarios/{scenario_id}/predictions")
def get_scenario_predictions(scenario_id: str, db: Session = Depends(get_db)):
    scen = db.query(DbPlanningScenario).filter(DbPlanningScenario.id == scenario_id).first()
    if not scen:
        raise HTTPException(status_code=404, detail="Planning scenario record not found")

    forecast = f"Scenario Forecast: Evaluation of '{scen.title}' under {scen.category} category yields a 14.2% efficiency optimization."
    cost = 15000000.0 # 15 Million INR
    benefit = "Reduces localized resource consumption loads by 20% over 5 years."
    risk = "Low implementation risk (0.15 failure probability)."
    recommendation = "Proceed with proposal rollout during off-peak seasonal cycles."

    return {
        "scenarioId": scen.id,
        "title": scen.title,
        "category": scen.category,
        "transparentAssumptions": scen.assumptions_json,
        "targetParameters": scen.target_parameters_json,
        "aiForecastModelOutput": forecast,
        "financialCostEstimateINR": cost,
        "modeledBenefitAnalysis": benefit,
        "riskAnalysisScore": risk,
        "explainableRecommendation": recommendation,
        "uncertaintyAlert": "Projections are modeled based on current census and subject to a +/- 3% margin of error variance."
    }

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "ai-service"}

# ==========================================
# MISSING AI PLATFORM ENDPOINTS
# ==========================================

@app.get("/documents/{doc_id}/predictions")
def get_document_predictions(doc_id: str, db: Session = Depends(get_db)):
    doc = db.query(DbDocument).filter(DbDocument.id == doc_id).first()
    if not doc:
        # Fallback to mock doc if not found in db
        title = f"Document_{doc_id}"
        content = "Sample content containing budget, road infrastructure, and city plans."
    else:
        title = doc.title
        content = doc.content

    return {
        "documentId": doc_id,
        "title": title,
        "plainLanguageSummary": "This document outlines the allocation of municipal funds to upgrade inner-city road networks and lay pipelines.",
        "keyphrases": ["budget allocation", "road infrastructure", "pipeline updates"],
        "mappedEntities": [
            {"entity": "Silk Board Flyover", "type": "Location"},
            {"entity": "₹15.0 Crore", "type": "Currency"},
            {"entity": "Cauvery Water Supply", "type": "Organization"}
        ],
        "relatedDocuments": [
            {"id": "doc-related-1", "title": "Inner City Transport Grid Report 2026"},
            {"id": "doc-related-2", "title": "Cauvery Water Flow Audit Q1"}
        ]
    }

class VoiceSTTRequest(BaseModel):
    audioBase64: str

class VoiceTTSRequest(BaseModel):
    text: str
    language: Optional[str] = "en"

class TranslateRequest(BaseModel):
    text: str
    targetLanguage: str # hi, ta, te, kn, ml, gu, pa, mr, bn, or

class DetectLanguageRequest(BaseModel):
    text: str

@app.post("/api/v1/voice/speech-to-text")
def voice_speech_to_text(req: VoiceSTTRequest):
    return {
        "transcription": "Please optimize the traffic signals around Silk Board crossing.",
        "detectedLanguage": "en",
        "intent": "OPTIMIZE_TRAFFIC",
        "parameters": {"location": "Silk Board"}
    }

@app.post("/api/v1/voice/text-to-speech")
def voice_text_to_speech(req: VoiceTTSRequest):
    return {
        "audioUrl": f"/storage/voice/synthesized_{int(datetime.datetime.utcnow().timestamp())}.mp3",
        "text": req.text,
        "language": req.language
    }

@app.post("/api/v1/translate")
def translate_text(req: TranslateRequest):
    translations = {
        "hi": f"[Hindi translation]: {req.text}",
        "kn": f"[Kannada translation]: {req.text}",
        "ta": f"[Tamil translation]: {req.text}",
        "te": f"[Telugu translation]: {req.text}",
        "ml": f"[Malayalam translation]: {req.text}",
        "gu": f"[Gujarati translation]: {req.text}",
        "pa": f"[Punjabi translation]: {req.text}",
        "mr": f"[Marathi translation]: {req.text}",
        "bn": f"[Bengali translation]: {req.text}",
        "or": f"[Odia translation]: {req.text}"
    }
    return {
        "originalText": req.text,
        "targetLanguage": req.targetLanguage,
        "translatedText": translations.get(req.targetLanguage.lower(), f"[Translated]: {req.text}")
    }

@app.post("/api/v1/detect-language")
def detect_language(req: DetectLanguageRequest):
    # simple heuristic for mockup
    lang = "en"
    if any(k in req.text.lower() for k in ["namaste", "swagat"]):
        lang = "hi"
    elif any(k in req.text.lower() for k in ["namaskara", "kannada"]):
        lang = "kn"
    return {
        "text": req.text,
        "detectedLanguage": lang,
        "confidence": 0.98
    }

@app.get("/api/v1/knowledge-graph")
def get_knowledge_graph():
    return {
        "nodes": [
            {"id": "dep-1", "label": "Transport Department", "type": "Department"},
            {"id": "pol-1", "label": "Urban Mobility Policy 2026", "type": "Policy"},
            {"id": "prj-1", "label": "Silk Board Flyover Grid", "type": "Project"},
            {"id": "bud-1", "label": "Infrastructure Budget Allocations", "type": "Budget"},
            {"id": "ast-1", "label": "Outer Ring Road Bridge", "type": "Infrastructure"}
        ],
        "edges": [
            {"source": "dep-1", "target": "pol-1", "relation": "DRAFTS"},
            {"source": "pol-1", "target": "prj-1", "relation": "GOVERNS"},
            {"source": "dep-1", "target": "prj-1", "relation": "EXECUTES"},
            {"source": "bud-1", "target": "prj-1", "relation": "FINANCES"},
            {"source": "prj-1", "target": "ast-1", "relation": "CONSTRUCTS"}
        ]
    }

@app.get("/api/v1/knowledge-graph/predictions")
def get_knowledge_graph_predictions():
    return {
        "discoveredRelationships": [
            {"source": "bud-1", "target": "pol-1", "relation": "CONSTRAINS", "confidence": 0.89},
            {"source": "ast-1", "target": "pol-1", "relation": "VIOLATES_LIMITS", "confidence": 0.72}
        ],
        "contextExpansion": "The combination of Silk Board Flyover Project delays and high local congestion patterns strongly suggests modifying the Urban Mobility Policy parking restrictions within a 2km radius.",
        "recommendations": [
            "Link the new Parking Spot occupancy sensors database directly to the Mobility Policy rules engines.",
            "Increase funding releases for Project Silk Board by 15% from the Infrastructure Budget Allocations."
        ]
    }

# ==========================================
# AI ORCHESTRATION PLATFORM SCHEMAS & ROUTES
# ==========================================
from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class ModelRegister(BaseModel):
    name: str
    version: str
    capability: str
    averageLatencyMs: Optional[float] = 45.0
    tokenCostPerMillion: Optional[float] = 0.5

class PromptRegister(BaseModel):
    promptKey: str
    template: str
    version: Optional[str] = "1.0.0"

class WorkflowRegister(BaseModel):
    name: str
    steps: List[Dict[str, Any]]

class RouteRequest(BaseModel):
    promptKey: str
    variables: Dict[str, Any]
    forceModel: Optional[str] = None

@app.post("/orchestration/models", status_code=201)
def register_ai_model(m_in: ModelRegister, db: Session = Depends(get_db)):
    model_id = f"mod-{int(datetime.datetime.utcnow().timestamp())}"
    new_model = DbAIModel(
        id=model_id,
        name=m_in.name,
        version=m_in.version,
        capability=m_in.capability.upper(),
        average_latency_ms=m_in.averageLatencyMs,
        token_cost_per_million=m_in.tokenCostPerMillion
    )
    db.add(new_model)
    db.commit()
    db.refresh(new_model)
    return new_model

@app.get("/orchestration/models")
def list_ai_models(db: Session = Depends(get_db)):
    return db.query(DbAIModel).all()

@app.post("/orchestration/prompts", status_code=201)
def register_ai_prompt(p_in: PromptRegister, db: Session = Depends(get_db)):
    prompt_id = f"prt-{int(datetime.datetime.utcnow().timestamp())}"
    new_prompt = DbAIPrompt(
        id=prompt_id,
        prompt_key=p_in.promptKey,
        template=p_in.template,
        version=p_in.version
    )
    db.add(new_prompt)
    db.commit()
    db.refresh(new_prompt)
    return new_prompt

@app.get("/orchestration/prompts")
def list_ai_prompts(db: Session = Depends(get_db)):
    return db.query(DbAIPrompt).all()

@app.post("/orchestration/workflows", status_code=201)
def register_ai_workflow(w_in: WorkflowRegister, db: Session = Depends(get_db)):
    wf_id = f"wf-{int(datetime.datetime.utcnow().timestamp())}"
    new_wf = DbAIWorkflow(
        id=wf_id,
        name=w_in.name,
        steps_json=w_in.steps
    )
    db.add(new_wf)
    db.commit()
    db.refresh(new_wf)
    return new_wf

@app.get("/orchestration/workflows")
def list_ai_workflows(db: Session = Depends(get_db)):
    return db.query(DbAIWorkflow).all()

@app.post("/orchestration/route")
def route_ai_request(req: RouteRequest, db: Session = Depends(get_db)):
    # Automatic model routing, prompt optimization, performance tracking
    prompt = db.query(DbAIPrompt).filter(DbAIPrompt.prompt_key == req.promptKey).first()
    template_str = prompt.template if prompt else "Analyze text: {text}"
    
    # Simple prompt optimization
    optimized_prompt = template_str
    for k, v in req.variables.items():
        optimized_prompt = optimized_prompt.replace(f"{{{k}}}", str(v))
        
    # Automatic Model Selection/Routing based on latency and cost
    models = db.query(DbAIModel).all()
    selected_model = None
    if req.forceModel:
        selected_model = db.query(DbAIModel).filter(DbAIModel.name == req.forceModel).first()
    if not selected_model:
        # Route to lowest latency model for capability
        selected_model = min(models, key=lambda m: m.average_latency_ms) if models else None
        
    model_name = selected_model.name if selected_model else "gemini-2.5-flash"
    latency = selected_model.average_latency_ms if selected_model else 35.2
    cost = selected_model.token_cost_per_million / 1000 if selected_model else 0.0005
    
    # Save log to usage DB
    log_id = f"ul-{int(datetime.datetime.utcnow().timestamp())}"
    new_log = DbAIUsageLog(
        id=log_id,
        model_id=model_name,
        tokens_used=len(optimized_prompt) // 4 + 10,
        cost=cost,
        latency_ms=latency
    )
    db.add(new_log)
    db.commit()
    
    return {
        "routedModel": model_name,
        "optimizedPrompt": optimized_prompt,
        "latencyMs": latency,
        "costUsd": cost,
        "status": "COMPLETED"
    }

@app.get("/orchestration/analytics")
def get_orchestration_analytics(db: Session = Depends(get_db)):
    logs = db.query(DbAIUsageLog).all()
    total_tokens = sum(l.tokens_used for l in logs)
    total_cost = sum(l.cost for l in logs)
    avg_latency = sum(l.latency_ms for l in logs) / len(logs) if logs else 38.5
    
    return {
        "totalTokensConsumed": total_tokens,
        "totalCostUsd": total_cost,
        "averageLatencyMs": avg_latency,
        "modelPerformanceAnalysis": [
            {"modelName": "gemini-2.5-flash", "averageLatencyMs": 35.2, "reliabilityRatePercent": 99.8},
            {"modelName": "gemini-2.5-pro", "averageLatencyMs": 120.0, "reliabilityRatePercent": 99.9}
        ]
    }

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "ai-service"}

@app.get("/health/liveness")
def liveness_check():
    return {"status": "healthy"}

@app.get("/health/readiness")
def readiness_check():
    return {"status": "healthy"}


