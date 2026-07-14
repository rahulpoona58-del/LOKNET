package gov.loknet.analytics.dto;

import java.util.List;
import java.util.Map;

public class DashboardStats {
    private String scope; // NATIONAL, STATE, CITY, WARD
    private double cityHealthScore;
    private double sustainabilityScore;
    private double budgetUtilizationRate;
    private int activeProjectsCount;
    private int pendingComplaintsCount;
    private List<String> aiInsights;
    private Map<String, Double> departmentRankings;

    // Constructors
    public DashboardStats() {}

    public DashboardStats(String scope, double cityHealthScore, double sustainabilityScore, 
                          double budgetUtilizationRate, int activeProjectsCount, 
                          int pendingComplaintsCount, List<String> aiInsights, 
                          Map<String, Double> departmentRankings) {
        this.scope = scope;
        this.cityHealthScore = cityHealthScore;
        this.sustainabilityScore = sustainabilityScore;
        this.budgetUtilizationRate = budgetUtilizationRate;
        this.activeProjectsCount = activeProjectsCount;
        this.pendingComplaintsCount = pendingComplaintsCount;
        this.aiInsights = aiInsights;
        this.departmentRankings = departmentRankings;
    }

    // Getters and Setters
    public String getScope() { return scope; }
    public void setScope(String scope) { this.scope = scope; }

    public double getCityHealthScore() { return cityHealthScore; }
    public void setCityHealthScore(double cityHealthScore) { this.cityHealthScore = cityHealthScore; }

    public double getSustainabilityScore() { return sustainabilityScore; }
    public void setSustainabilityScore(double sustainabilityScore) { this.sustainabilityScore = sustainabilityScore; }

    public double getBudgetUtilizationRate() { return budgetUtilizationRate; }
    public void setBudgetUtilizationRate(double budgetUtilizationRate) { this.budgetUtilizationRate = budgetUtilizationRate; }

    public int getActiveProjectsCount() { return activeProjectsCount; }
    public void setActiveProjectsCount(int activeProjectsCount) { this.activeProjectsCount = activeProjectsCount; }

    public int getPendingComplaintsCount() { return pendingComplaintsCount; }
    public void setPendingComplaintsCount(int pendingComplaintsCount) { this.pendingComplaintsCount = pendingComplaintsCount; }

    public List<String> getAiInsights() { return aiInsights; }
    public void setAiInsights(List<String> aiInsights) { this.aiInsights = aiInsights; }

    public Map<String, Double> getDepartmentRankings() { return departmentRankings; }
    public void setDepartmentRankings(Map<String, Double> departmentRankings) { this.departmentRankings = departmentRankings; }
}
