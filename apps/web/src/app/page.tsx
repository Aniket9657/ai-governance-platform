import { DashboardOverview } from "@/components/dashboard/overview";

export default function HomePage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">
          Governance Intelligence Dashboard
        </h1>
        <p className="mt-1 text-sm text-gray-500">
          Evidence-grounded overview of government projects, spending, and
          infrastructure across India
        </p>
      </div>
      <DashboardOverview />
    </div>
  );
}
