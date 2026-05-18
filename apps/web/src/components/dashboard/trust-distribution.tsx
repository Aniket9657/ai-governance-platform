"use client";

import {
  PieChart,
  Pie,
  Cell,
  ResponsiveContainer,
  Tooltip,
  Legend,
} from "recharts";

const trustData = [
  { name: "High Trust", value: 0, color: "#16a34a" },
  { name: "Medium Trust", value: 0, color: "#ca8a04" },
  { name: "Low Trust", value: 0, color: "#dc2626" },
];

export function TrustDistribution() {
  const hasData = trustData.some((d) => d.value > 0);

  return (
    <div className="rounded-xl border bg-white p-6 shadow-sm">
      <h3 className="text-lg font-semibold text-gray-900">
        Source Trust Distribution
      </h3>
      <p className="mt-1 text-sm text-gray-500">
        Trust tier breakdown of indexed sources
      </p>
      <div className="mt-4 h-64 flex items-center justify-center">
        {hasData ? (
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={trustData}
                cx="50%"
                cy="50%"
                innerRadius={60}
                outerRadius={80}
                paddingAngle={5}
                dataKey="value"
              >
                {trustData.map((entry) => (
                  <Cell key={entry.name} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        ) : (
          <div className="text-center">
            <div className="mx-auto h-16 w-16 rounded-full bg-gray-100 flex items-center justify-center">
              <svg className="h-8 w-8 text-gray-400" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" d="M9 12.75 11.25 15 15 9.75m-3-7.036A11.959 11.959 0 0 1 3.598 6 11.99 11.99 0 0 0 3 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285Z" />
              </svg>
            </div>
            <p className="mt-3 text-sm text-gray-500">
              No sources indexed yet
            </p>
            <p className="text-xs text-gray-400">
              Configure the Source Registry to begin
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
