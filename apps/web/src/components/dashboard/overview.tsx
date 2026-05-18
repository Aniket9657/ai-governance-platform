"use client";

import { StatsCards } from "./stats-cards";
import { ProjectStatusChart } from "./project-status-chart";
import { RecentProjects } from "./recent-projects";
import { TrustDistribution } from "./trust-distribution";

export function DashboardOverview() {
  return (
    <div className="space-y-6">
      <StatsCards />
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <ProjectStatusChart />
        <TrustDistribution />
      </div>
      <RecentProjects />
    </div>
  );
}
