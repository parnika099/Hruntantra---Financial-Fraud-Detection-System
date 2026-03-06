"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { AlertTriangle } from "lucide-react";

const demoExplanation = {
  entity_id: "acc-001",
  risk_score: 82,
  severity: "High Risk",
  reasons: [
    "Connected to 4 suspicious accounts",
    "Transaction volume increased suddenly",
    "Device linked to previous fraud case",
  ],
  graph_context: "User → Account → 4 suspicious accounts; Device shared with fraud case.",
};

export default function ExplainPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">AI Risk Explanation</h1>
        <p className="text-[hsl(var(--muted-foreground))]">
          Human-readable explanations for risk decisions (Graph RAG)
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <AlertTriangle className="h-5 w-5 text-orange-500" />
            Risk Score: {demoExplanation.risk_score} ({demoExplanation.severity})
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div>
            <h4 className="mb-2 text-sm font-medium">Entity</h4>
            <p className="text-sm text-[hsl(var(--muted-foreground))]">
              Account {demoExplanation.entity_id}
            </p>
          </div>
          <div>
            <h4 className="mb-2 text-sm font-medium">Reasons</h4>
            <ul className="list-inside list-disc space-y-1 text-sm">
              {demoExplanation.reasons.map((r, i) => (
                <li key={i}>{r}</li>
              ))}
            </ul>
          </div>
          <div>
            <h4 className="mb-2 text-sm font-medium">Graph Context</h4>
            <p className="rounded bg-[hsl(var(--muted))] p-3 text-sm font-mono">
              {demoExplanation.graph_context}
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
