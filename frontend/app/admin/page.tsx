"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

const demoUsers = [
  { id: "usr-001", email: "admin@runa-tantra.dev", role: "Admin", is_active: true },
  { id: "usr-002", email: "analyst@runa-tantra.dev", role: "Fraud Analyst", is_active: true },
];

export default function AdminPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Admin Panel</h1>
        <p className="text-[hsl(var(--muted-foreground))]">
          Manage users, roles, and system settings
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Users</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-[hsl(var(--border))]">
                  <th className="pb-3 text-left text-sm font-medium">ID</th>
                  <th className="pb-3 text-left text-sm font-medium">Email</th>
                  <th className="pb-3 text-left text-sm font-medium">Role</th>
                  <th className="pb-3 text-left text-sm font-medium">Status</th>
                  <th className="pb-3 text-left text-sm font-medium">Actions</th>
                </tr>
              </thead>
              <tbody>
                {demoUsers.map((user) => (
                  <tr key={user.id} className="border-b border-[hsl(var(--border))]/50">
                    <td className="py-4 text-sm">{user.id}</td>
                    <td className="py-4 text-sm">{user.email}</td>
                    <td className="py-4"><Badge variant="secondary">{user.role}</Badge></td>
                    <td className="py-4 text-sm">{user.is_active ? "Active" : "Inactive"}</td>
                    <td className="py-4 text-sm text-[hsl(var(--primary))]">Edit</td>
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
