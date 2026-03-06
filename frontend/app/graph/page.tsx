"use client";

import { useEffect, useRef } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import cytoscape from "cytoscape";

const demoElements = [
  { data: { id: "usr-001", label: "User 1" } },
  { data: { id: "usr-002", label: "User 2" } },
  { data: { id: "acc-001", label: "Account A" } },
  { data: { id: "acc-002", label: "Account B" } },
  { data: { id: "tx-001", label: "Tx 1" } },
  { data: { id: "dev-001", label: "Device X" } },
  { data: { id: "usr-001-acc-001", source: "usr-001", target: "acc-001", label: "owns" } },
  { data: { id: "usr-002-acc-002", source: "usr-002", target: "acc-002", label: "owns" } },
  { data: { id: "acc-001-tx-001", source: "acc-001", target: "tx-001", label: "sends" } },
  { data: { id: "tx-001-acc-002", source: "tx-001", target: "acc-002", label: "to" } },
  { data: { id: "usr-001-dev-001", source: "usr-001", target: "dev-001", label: "uses" } },
];

export default function GraphPage() {
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!containerRef.current) return;

    const cy = cytoscape({
      container: containerRef.current,
      elements: demoElements,
      style: [
        {
          selector: "node",
          style: {
            "background-color": "#22c55e",
            label: "data(label)",
            "text-valign": "center",
            "text-halign": "center",
            color: "#fff",
            "font-size": "10px",
          },
        },
        {
          selector: "edge",
          style: {
            width: 2,
            "line-color": "#64748b",
            "target-arrow-color": "#64748b",
            "target-arrow-shape": "triangle",
            "curve-style": "bezier",
            label: "data(label)",
            "font-size": "8px",
          },
        },
      ],
      layout: { name: "cose" },
    });

    return () => cy.destroy();
  }, []);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Graph Visualization</h1>
        <p className="text-[hsl(var(--muted-foreground))]">
          Interactive knowledge graph of entities and relationships
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Entity Relationships</CardTitle>
          <p className="text-sm text-[hsl(var(--muted-foreground))]">
            Nodes: User, Account, Transaction, Device, Location
          </p>
        </CardHeader>
        <CardContent>
          <div
            ref={containerRef}
            className="h-[500px] w-full rounded-lg border border-[hsl(var(--border))] bg-[hsl(var(--background))]"
          />
        </CardContent>
      </Card>
    </div>
  );
}
