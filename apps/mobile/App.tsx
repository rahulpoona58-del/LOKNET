import React, { useState, useEffect } from "react";
import {
  StyleSheet,
  Text,
  View,
  ScrollView,
  TouchableOpacity,
  TextInput,
  Alert,
  ActivityIndicator
} from "react-native";
import { StatusBar } from "expo-status-bar";

// Mock AsyncStorage interface for simulated offline persistence
const mockStorage: Record<string, string> = {};
const AsyncStorage = {
  getItem: async (key: string): Promise<string | null> => {
    return mockStorage[key] || null;
  },
  setItem: async (key: string, value: string): Promise<void> => {
    mockStorage[key] = value;
  }
};

interface ComplaintItem {
  id: string;
  title: string;
  description: string;
  category: string;
  timestamp: string;
}

interface MessageItem {
  sender: string;
  text: string;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<string>("DASHBOARD");
  
  // States
  const [complaintTitle, setComplaintTitle] = useState("");
  const [complaintDesc, setComplaintDesc] = useState("");
  const [complaintCategory, setComplaintCategory] = useState("ROADS");
  
  const [sosStatus, setSosStatus] = useState("STANDBY");
  const [aiQuery, setAiQuery] = useState("");
  const [aiReplies, setAiReplies] = useState<MessageItem[]>([
    { sender: "AI", text: "Welcome to LOKNET Citizen AI support. How can I help you find municipal details?" }
  ]);

  const [offlineQueue, setOfflineQueue] = useState<ComplaintItem[]>([]);
  const [isOnline, setIsOnline] = useState(true);

  // Load offline queue on start
  useEffect(() => {
    const loadQueue = async () => {
      const stored = await AsyncStorage.getItem("offline_complaints");
      if (stored) {
        setOfflineQueue(JSON.parse(stored));
      }
    };
    loadQueue();
  }, []);

  // SOS panic trigger handler
  const handleSOS = () => {
    setSosStatus("ACTIVATING");
    global.setTimeout(() => {
      setSosStatus("ALERT_DISPATCHED");
      Alert.alert("Emergency SOS", "SOS signal dispatched to municipal responders with GPS coordinates [12.97, 77.59].");
    }, 1500);
  };

  // Complaint Submission (handles offline queueing)
  const submitComplaint = async () => {
    if (!complaintTitle || !complaintDesc) {
      Alert.alert("Error", "Please fill in all complaint details.");
      return;
    }

    const newComplaint: ComplaintItem = {
      id: `comp-${Date.now()}`,
      title: complaintTitle,
      description: complaintDesc,
      category: complaintCategory,
      timestamp: new Date().toISOString()
    };

    if (!isOnline) {
      const updatedQueue = [...offlineQueue, newComplaint];
      setOfflineQueue(updatedQueue);
      await AsyncStorage.setItem("offline_complaints", JSON.stringify(updatedQueue));
      Alert.alert("Offline Mode", "Complaint queued locally. It will sync automatically when connection restores.");
    } else {
      Alert.alert("Success", "Complaint successfully transmitted to LOKNET systems.");
    }

    setComplaintTitle("");
    setComplaintDesc("");
  };

  // Sync offline queue
  const syncQueue = async () => {
    if (offlineQueue.length === 0) {
      Alert.alert("Sync Status", "Local offline queue is empty.");
      return;
    }
    Alert.alert("Synchronizing", `Transmitted ${offlineQueue.length} queued complaints to backend.`);
    setOfflineQueue([]);
    await AsyncStorage.setItem("offline_complaints", JSON.stringify([]));
  };

  // AI Chat controller
  const sendAiMessage = () => {
    if (!aiQuery) return;
    const userMsg: MessageItem = { sender: "USER", text: aiQuery };
    const replyText = aiQuery.toLowerCase().includes("budget")
      ? "LOKNET AI: 450,000,000 INR has been allocated across municipal departments for the current fiscal period."
      : "LOKNET AI: Checked document indexes. Project segment road repaving is currently scheduled for execution in Zone 4.";
    const assistantReply: MessageItem = { sender: "AI", text: replyText };

    setAiReplies([...aiReplies, userMsg, assistantReply]);
    setAiQuery("");
  };

  return (
    <View style={styles.container}>
      {/* Header */}
      <View style={styles.header}>
        <Text style={styles.headerTitle}>LOKNET MOBILE</Text>
        <TouchableOpacity 
          style={[styles.networkBadge, { backgroundColor: isOnline ? "#059669" : "#dc2626" }]}
          onPress={() => setIsOnline(!isOnline)}
        >
          <Text style={styles.networkText}>{isOnline ? "ONLINE" : "OFFLINE"}</Text>
        </TouchableOpacity>
      </View>

      {/* Screen Area */}
      <ScrollView style={styles.scrollArea}>
        {activeTab === "DASHBOARD" && (
          <View style={styles.card}>
            <Text style={styles.cardTitle}>Citizen Dashboard</Text>
            <Text style={styles.cardLabel}>Active Warnings: 2 (Flood Zone 4 Alert)</Text>
            <Text style={styles.cardLabel}>Liveness Score: 92.5/100 (Optimal)</Text>
            <View style={styles.separator} />
            <Text style={styles.sectionHeader}>Quick Stats</Text>
            <Text style={styles.statLabel}>- Water grid capacity: 82.5%</Text>
            <Text style={styles.statLabel}>- Traffic congestion index: LOW</Text>
            <Text style={styles.statLabel}>- Active municipal projects: 12</Text>
          </View>
        )}

        {activeTab === "COMPLAINT" && (
          <View style={styles.card}>
            <Text style={styles.cardTitle}>Report Municipal Issue</Text>
            
            <Text style={styles.inputLabel}>Title</Text>
            <TextInput 
              style={styles.textInput} 
              placeholder="e.g. Broken Water Pipe"
              value={complaintTitle}
              onChangeText={setComplaintTitle}
            />

            <Text style={styles.inputLabel}>Category</Text>
            <TextInput 
              style={styles.textInput} 
              placeholder="ROADS, WATER, ELECTRICITY"
              value={complaintCategory}
              onChangeText={setComplaintCategory}
            />

            <Text style={styles.inputLabel}>Details</Text>
            <TextInput 
              style={[styles.textInput, { height: 80 }]} 
              multiline
              placeholder="Enter descriptive details of the damage..."
              value={complaintDesc}
              onChangeText={setComplaintDesc}
            />

            <TouchableOpacity style={styles.submitBtn} onPress={submitComplaint}>
              <Text style={styles.submitBtnText}>Submit Complaint</Text>
            </TouchableOpacity>
          </View>
        )}

        {activeTab === "AI" && (
          <View style={styles.card}>
            <Text style={styles.cardTitle}>AI Assistant Chat</Text>
            <View style={styles.chatBox}>
              {aiReplies.map((r: MessageItem, index: number) => (
                <View 
                  key={index} 
                  style={[
                    styles.chatBubble, 
                    r.sender === "USER" ? styles.userBubble : styles.aiBubble
                  ]}
                >
                  <Text style={styles.chatText}>{r.text}</Text>
                </View>
              ))}
            </View>
            <View style={styles.chatInputRow}>
              <TextInput 
                style={[styles.textInput, { flex: 1, marginBottom: 0 }]} 
                placeholder="Ask about budgets, projects..."
                value={aiQuery}
                onChangeText={setAiQuery}
              />
              <TouchableOpacity style={styles.sendBtn} onPress={sendAiMessage}>
                <Text style={styles.sendBtnText}>Send</Text>
              </TouchableOpacity>
            </View>
          </View>
        )}

        {activeTab === "WALLET" && (
          <View style={styles.card}>
            <Text style={styles.cardTitle}>Secure Document Wallet</Text>
            <View style={styles.docItem}>
              <Text style={styles.docName}>Passport Identity Card</Text>
              <Text style={styles.docStatus}>VERIFIED</Text>
            </View>
            <View style={styles.docItem}>
              <Text style={styles.docName}>Municipal Parking Pass</Text>
              <Text style={styles.docStatus}>ACTIVE</Text>
            </View>
            <View style={styles.docItem}>
              <Text style={styles.docName}>Voter Identification Credentials</Text>
              <Text style={styles.docStatus}>VERIFIED</Text>
            </View>
          </View>
        )}

        {activeTab === "SOS" && (
          <View style={[styles.card, { alignItems: "center" }]}>
            <Text style={styles.cardTitle}>Emergency SOS Center</Text>
            <Text style={styles.sosWarning}>Pressing this button will dispatch police, fire, and ambulance assets to your GPS coordinate location.</Text>
            
            <TouchableOpacity 
              style={[
                styles.sosBigBtn, 
                { backgroundColor: sosStatus === "ALERT_DISPATCHED" ? "#059669" : "#dc2626" }
              ]} 
              onPress={handleSOS}
            >
              {sosStatus === "ACTIVATING" ? (
                <ActivityIndicator size="large" color="#ffffff" />
              ) : (
                <Text style={styles.sosBigBtnText}>
                  {sosStatus === "ALERT_DISPATCHED" ? "DISPATCHED" : "PANIC SOS"}
                </Text>
              )}
            </TouchableOpacity>

            <Text style={styles.sosStatusLabel}>Status: {sosStatus}</Text>
          </View>
        )}

        {activeTab === "OFFLINE" && (
          <View style={styles.card}>
            <Text style={styles.cardTitle}>Offline Synchronization</Text>
            <Text style={styles.statLabel}>Complaints Queued: {offlineQueue.length}</Text>
            
            {offlineQueue.map((c: ComplaintItem, i: number) => (
              <View key={i} style={styles.queueItem}>
                <Text style={styles.queueTitle}>{c.title}</Text>
                <Text style={styles.queueDesc}>{c.description}</Text>
              </View>
            ))}

            <TouchableOpacity style={styles.syncBtn} onPress={syncQueue}>
              <Text style={styles.syncBtnText}>Sync Local Data</Text>
            </TouchableOpacity>
          </View>
        )}
      </ScrollView>

      {/* Footer Nav Bar */}
      <View style={styles.footer}>
        <TouchableOpacity style={styles.navBtn} onPress={() => setActiveTab("DASHBOARD")}>
          <Text style={[styles.navText, activeTab === "DASHBOARD" && styles.activeNavText]}>Dash</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.navBtn} onPress={() => setActiveTab("COMPLAINT")}>
          <Text style={[styles.navText, activeTab === "COMPLAINT" && styles.activeNavText]}>Report</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.navBtn} onPress={() => setActiveTab("AI")}>
          <Text style={[styles.navText, activeTab === "AI" && styles.activeNavText]}>AI</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.navBtn} onPress={() => setActiveTab("WALLET")}>
          <Text style={[styles.navText, activeTab === "WALLET" && styles.activeNavText]}>Wallet</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.navBtn} onPress={() => setActiveTab("SOS")}>
          <Text style={[styles.navText, activeTab === "SOS" && styles.activeNavText]}>SOS</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.navBtn} onPress={() => setActiveTab("OFFLINE")}>
          <Text style={[styles.navText, activeTab === "OFFLINE" && styles.activeNavText]}>Sync</Text>
        </TouchableOpacity>
      </View>

      <StatusBar style="light" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#f3f4f6"
  },
  header: {
    height: 70,
    backgroundColor: "#1e3a8a",
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    paddingHorizontal: 20,
    paddingTop: 20
  },
  headerTitle: {
    fontSize: 18,
    fontWeight: "bold",
    color: "#ffffff"
  },
  networkBadge: {
    paddingHorizontal: 10,
    paddingVertical: 5,
    borderRadius: 5
  },
  networkText: {
    color: "#ffffff",
    fontWeight: "bold",
    fontSize: 12
  },
  scrollArea: {
    flex: 1,
    padding: 15
  },
  card: {
    backgroundColor: "#ffffff",
    borderRadius: 10,
    padding: 15,
    marginBottom: 20,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 5,
    elevation: 3
  },
  cardTitle: {
    fontSize: 16,
    fontWeight: "bold",
    color: "#111827",
    marginBottom: 10
  },
  cardLabel: {
    fontSize: 14,
    color: "#374151",
    marginBottom: 5
  },
  separator: {
    height: 1,
    backgroundColor: "#e5e7eb",
    marginVertical: 10
  },
  sectionHeader: {
    fontSize: 15,
    fontWeight: "bold",
    color: "#1e3a8a",
    marginBottom: 5
  },
  statLabel: {
    fontSize: 14,
    color: "#4b5563",
    marginBottom: 3
  },
  inputLabel: {
    fontSize: 14,
    fontWeight: "bold",
    color: "#374151",
    marginBottom: 5
  },
  textInput: {
    height: 40,
    borderColor: "#d1d5db",
    borderWidth: 1,
    borderRadius: 5,
    paddingHorizontal: 10,
    marginBottom: 15,
    backgroundColor: "#f9fafb"
  },
  submitBtn: {
    backgroundColor: "#1e3a8a",
    height: 45,
    borderRadius: 5,
    alignItems: "center",
    justifyContent: "center"
  },
  submitBtnText: {
    color: "#ffffff",
    fontWeight: "bold",
    fontSize: 16
  },
  chatBox: {
    height: 250,
    borderColor: "#e5e7eb",
    borderWidth: 1,
    borderRadius: 5,
    padding: 10,
    marginBottom: 15,
    backgroundColor: "#f9fafb"
  },
  chatBubble: {
    padding: 8,
    borderRadius: 8,
    marginBottom: 10,
    maxWidth: "80%"
  },
  userBubble: {
    backgroundColor: "#bfdbfe",
    alignSelf: "flex-end"
  },
  aiBubble: {
    backgroundColor: "#e5e7eb",
    alignSelf: "flex-start"
  },
  chatText: {
    fontSize: 14,
    color: "#111827"
  },
  chatInputRow: {
    flexDirection: "row"
  },
  sendBtn: {
    backgroundColor: "#1e3a8a",
    marginLeft: 10,
    paddingHorizontal: 15,
    borderRadius: 5,
    justifyContent: "center"
  },
  sendBtnText: {
    color: "#ffffff",
    fontWeight: "bold"
  },
  docItem: {
    flexDirection: "row",
    justifyContent: "space-between",
    paddingVertical: 10,
    borderBottomColor: "#f3f4f6",
    borderBottomWidth: 1
  },
  docName: {
    fontSize: 14,
    color: "#111827"
  },
  docStatus: {
    fontSize: 12,
    fontWeight: "bold",
    color: "#059669"
  },
  sosWarning: {
    fontSize: 14,
    color: "#dc2626",
    textAlign: "center",
    marginBottom: 20
  },
  sosBigBtn: {
    width: 140,
    height: 140,
    borderRadius: 70,
    alignItems: "center",
    justifyContent: "center",
    marginBottom: 20,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.3,
    shadowRadius: 5,
    elevation: 6
  },
  sosBigBtnText: {
    color: "#ffffff",
    fontWeight: "bold",
    fontSize: 18
  },
  sosStatusLabel: {
    fontSize: 14,
    fontWeight: "bold",
    color: "#4b5563"
  },
  queueItem: {
    padding: 10,
    borderColor: "#e5e7eb",
    borderWidth: 1,
    borderRadius: 5,
    marginBottom: 10,
    backgroundColor: "#fafafa"
  },
  queueTitle: {
    fontWeight: "bold",
    fontSize: 14,
    color: "#111827"
  },
  queueDesc: {
    fontSize: 12,
    color: "#4b5563"
  },
  syncBtn: {
    backgroundColor: "#059669",
    height: 40,
    borderRadius: 5,
    alignItems: "center",
    justifyContent: "center",
    marginTop: 10
  },
  syncBtnText: {
    color: "#ffffff",
    fontWeight: "bold"
  },
  footer: {
    height: 60,
    backgroundColor: "#ffffff",
    flexDirection: "row",
    borderTopColor: "#e5e7eb",
    borderTopWidth: 1
  },
  navBtn: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center"
  },
  navText: {
    fontSize: 12,
    color: "#6b7280"
  },
  activeNavText: {
    color: "#1e3a8a",
    fontWeight: "bold"
  }
});
