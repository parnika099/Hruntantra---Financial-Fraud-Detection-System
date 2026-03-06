"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

const demoLogs = [
  { id: "log-001", event_type: "login", actor_id: "usr-001", details: "success", timestamp: "2024-03-06 10:32:00" },
  { id: "log-002", event_type: "alert_triggered", resource_id: "alt-001", details: "risk_score: 82", timestamp: "2024-03-06 10:30:15" },
  { id: "log-003", event_type: "investigation_opened", actor_id: "usr-002", resource_id: "inv-001", timestamp: "2024-03-06 10:28:00" },
];

export default function LogsPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Audit Logs</h1>
        <p className="text-[hsl(var(--muted-foreground))]">
          SIEM-style system logs and security events
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Recent Events</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-[hsl(var(--border))]">
                  <th className="pb-3 text-left text-sm font-medium">Time</th>
                  <th className="pb-3 text-left text-sm font-medium">Event Type</th>
                  <th className="pb-3 text-left text-sm font-medium">Actor</th>
                  <th className="pb-3 text-left text-sm font-medium">Resource</th>
                  <th className="pb-3 text-left text-sm font-medium">Details</th>
                </tr>
              </thead>
              <tbody>
                {demoLogs.map((log) => (
                  <tr key={log.id} className="border-b border-[hsl(var(--border))]/50">
                    <td className="py-4 text-sm font-mono">{log.timestamp}</td>
                    <td className="py-4 text-sm">{log.event_type}</td>
                    <td className="py-4 text-sm">{log.actor_id || "-"}</td>
                    <td className="py-4 text-sm">{log.resource_id || "-"}</td>
                    <td className="py-4 text-sm text-[hsl(var(--muted-foreground))]">{log.details}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
