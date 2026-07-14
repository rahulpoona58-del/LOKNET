package gov.loknet.analytics.controller;

import gov.loknet.analytics.dto.DashboardStats;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/governance")
public class AnalyticsController {

    @GetMapping("/dashboard")
    public DashboardStats getDashboardStats(@RequestParam(value = "scope", defaultValue = "CITY") String scope) {
        String activeScope = scope.toUpperCase();
        
        // Define mock AI insights and department scores based on requested governance level
        List<String> insights;
        Map<String, Double> rankings = new HashMap<>();

        if ("NATIONAL".equals(activeScope)) {
            insights = Arrays.asList(
                "National carbon emissions show positive 3.5% reduction trend.",
                "Infrastructure index remains optimal across tier-1 municipalities."
            );
            rankings.put("TRANSPORT", 91.5);
            rankings.put("HEALTHCARE", 88.2);
            rankings.put("WATER_SANITATION", 84.0);
        } else if ("STATE".equals(activeScope)) {
            insights = Arrays.asList(
                "State-wide reservoir levels are sufficient for current seasonal demand.",
                "Healthcare capacity utilization is stable at 76.5%."
            );
            rankings.put("TRANSPORT", 87.0);
            rankings.put("HEALTHCARE", 89.4);
            rankings.put("EDUCATION", 81.2);
        } else {
            insights = Arrays.asList(
                "City power grid stability index is marked as HIGH.",
                "Ward-wise waste bin collection frequency matches target SLA metrics."
            );
            rankings.put("TRANSPORT", 85.5);
            rankings.put("SUSTAINABILITY", 90.0);
            rankings.put("COMPLAINTS_RESOLVED", 94.2);
        }

        return new DashboardStats(
            activeScope,
            88.4,
            84.6,
            0.92,
            42,
            15,
            insights,
            rankings
        );
    }

    @GetMapping("/health")
    public Map<String, String> healthCheck() {
        Map<String, String> status = new HashMap<>();
        status.put("status", "healthy");
        status.put("service", "analytics-service");
        return status;
    }
}
