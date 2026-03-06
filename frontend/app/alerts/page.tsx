"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

const demoAlerts = [
  {
    id: "alt-001",
    entity_type: "Account",
    entity_id: "acc-001",
    risk_score: 82,
    severity: "high",
    summary: "Connected to 4 suspicious accounts; transaction volume spike",
    status: "open",
    created_at: "2024-03-06 10:32",
  },
  {
    id: "alt-002",
    entity_type: "Transaction",
    entity_id: "tx-001",
    risk_score: 65,
    severity: "medium",
    summary: "Device linked to previous fraud case",
    status: "investigating",
    created_at: "2024-03-06 09:15",
  },
];

function SeverityBadge({ severity }: { severity: string }) {
  const colors: Record<string, string> = {
    low: "bg-green-500/20 text-green-400",
    medium: "bg-yellow-500/20 text-yellow-400",
    high: "bg-orange-500/20 text-orange-400",
    critical: "bg-red-500/20 text-red-400",
  };
  return (
    <span className={cn("rounded px-2 py-0.5 text-xs font-medium", colors[severity] || "bg-gray-500/20")}>
      {severity}
    </span>
  );
}

function cn(...args: (string | undefined)[]) {
  return args.filter(Boolean).join(" ");
}

export default function AlertsPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Fraud Alerts</h1>
        <p className="text-[hsl(var(--muted-foreground))]">
          Flagged transactions and suspicious accounts
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Active Alerts</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-[hsl(var(--border))]">
                  <th className="pb-3 text-left text-sm font-medium">ID</th>
                  <th className="pb-3 text-left text-sm font-medium">Entity</th>
                  <th className="pb-3 text-left text-sm font-medium">Risk Score</th>
                  <th className="pb-3 text-left text-sm font-medium">Severity</th>
                  <th className="pb-3 text-left text-sm font-medium">Summary</th>
                  <th className="pb-3 text-left text-sm font-medium">Status</th>
                  <th className="pb-3 text-left text-sm font-medium">Time</th>
                </tr>
              </thead>
              <tbody>
                {demoAlerts.map((alert) => (
                  <tr key={alert.id} className="border-b border-[hsl(var(--border))]/50">
                    <td className="py-4 text-sm">{alert.id}</td>
                    <td className="py-4 text-sm">{alert.entity_type} / {alert.entity_id}</td>
                    <td className="py-4 text-sm font-mono">{alert.risk_score}</td>
                    <td className="py-4"><SeverityBadge severity={alert.severity} /></td>
                    <td className="py-4 text-sm text-[hsl(var(--muted-foreground))] max-w-xs truncate">
                      {alert.summary}
                    </td>
                    <td className="py-4">
                      <Badge variant="secondary">{alert.status}</Badge>
                    </td>
                    <td className="py-4 text-sm text-[hsl(var(--muted-foreground))]">{alert.created_at}</td>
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
