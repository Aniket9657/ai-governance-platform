"use client";

interface TrustBadgeProps {
  tier: string;
}

function TrustBadge({ tier }: TrustBadgeProps) {
  const styles: Record<string, string> = {
    high: "bg-green-100 text-green-800 border-green-300",
    medium: "bg-yellow-100 text-yellow-800 border-yellow-300",
    low: "bg-red-100 text-red-800 border-red-300",
  };

  return (
    <span
      className={`inline-flex items-center rounded-full border px-2 py-0.5 text-xs font-medium ${
        styles[tier] || styles.low
      }`}
    >
      {tier.charAt(0).toUpperCase() + tier.slice(1)}
    </span>
  );
}

export function RecentProjects() {
  return (
    <div className="rounded-xl border bg-white shadow-sm">
      <div className="border-b px-6 py-4">
        <h3 className="text-lg font-semibold text-gray-900">
          Recent Projects
        </h3>
        <p className="mt-1 text-sm text-gray-500">
          Latest projects tracked from trusted sources
        </p>
      </div>
      <div className="p-6">
        <div className="flex flex-col items-center justify-center py-12">
          <div className="mx-auto h-16 w-16 rounded-full bg-gray-100 flex items-center justify-center">
            <svg className="h-8 w-8 text-gray-400" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" d="M2.25 12.75V12A2.25 2.25 0 0 1 4.5 9.75h15A2.25 2.25 0 0 1 21.75 12v.75m-8.69-6.44-2.12-2.12a1.5 1.5 0 0 0-1.061-.44H4.5A2.25 2.25 0 0 0 2.25 6v12a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 18V9a2.25 2.25 0 0 0-2.25-2.25h-5.379a1.5 1.5 0 0 1-1.06-.44Z" />
            </svg>
          </div>
          <p className="mt-3 text-sm font-medium text-gray-900">
            No projects tracked yet
          </p>
          <p className="mt-1 text-sm text-gray-500">
            Projects will appear here once data is ingested from government
            portals, tenders, and official documents.
          </p>
        </div>
      </div>
    </div>
  );
}
