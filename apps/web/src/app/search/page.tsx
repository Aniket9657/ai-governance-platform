"use client";

import { useState } from "react";

export default function SearchPage() {
  const [query, setQuery] = useState("");
  const [hasSearched, setHasSearched] = useState(false);

  const handleSearch = () => {
    if (query.trim()) {
      setHasSearched(true);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">
          Evidence-Grounded Search
        </h1>
        <p className="mt-1 text-sm text-gray-500">
          Ask questions about government projects, budgets, and schemes. All
          answers are backed by cited, verifiable sources.
        </p>
      </div>

      {/* Search input */}
      <div className="rounded-xl border bg-white p-6 shadow-sm">
        <div className="flex gap-3">
          <input
            type="text"
            placeholder="e.g., What is the current status of PM Gati Shakti projects in Maharashtra?"
            className="flex-1 rounded-lg border border-gray-300 px-4 py-3 text-sm focus:border-primary-500 focus:outline-none focus:ring-1 focus:ring-primary-500"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleSearch()}
          />
          <button
            className="rounded-lg bg-primary-600 px-6 py-3 text-sm font-medium text-white hover:bg-primary-700"
            onClick={handleSearch}
          >
            Search
          </button>
        </div>

        {/* Filters */}
        <div className="mt-4 flex flex-wrap gap-3">
          <select className="rounded-lg border border-gray-300 px-3 py-1.5 text-xs">
            <option value="">All States</option>
            <option value="maharashtra">Maharashtra</option>
            <option value="karnataka">Karnataka</option>
            <option value="delhi">Delhi</option>
          </select>
          <select className="rounded-lg border border-gray-300 px-3 py-1.5 text-xs">
            <option value="">All Ministries</option>
            <option value="morth">Ministry of Road Transport</option>
            <option value="mohua">Ministry of Housing</option>
            <option value="mor">Ministry of Railways</option>
          </select>
          <select className="rounded-lg border border-gray-300 px-3 py-1.5 text-xs">
            <option value="">Min Trust: Any</option>
            <option value="high">High Trust Only</option>
            <option value="medium">Medium Trust+</option>
          </select>
        </div>
      </div>

      {/* Results */}
      {hasSearched && (
        <div className="rounded-xl border bg-white p-6 shadow-sm">
          <div className="flex items-start gap-3">
            <div className="mt-0.5 h-6 w-6 rounded-full bg-yellow-100 flex items-center justify-center flex-shrink-0">
              <svg className="h-4 w-4 text-yellow-600" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" d="M12 9v3.75m9-.75a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9 3.75h.008v.008H12v-.008Z" />
              </svg>
            </div>
            <div>
              <p className="text-sm font-medium text-gray-900">
                Insufficient verified evidence available.
              </p>
              <p className="mt-1 text-sm text-gray-600">
                The RAG pipeline requires data ingestion from trusted government
                sources before evidence-grounded answers can be generated. No
                speculative or fabricated information is provided.
              </p>
              <div className="mt-3 rounded-lg bg-gray-50 p-3">
                <p className="text-xs font-medium text-gray-700">
                  Retrieval Details
                </p>
                <ul className="mt-1 space-y-1 text-xs text-gray-500">
                  <li>Confidence: 0%</li>
                  <li>Evidence Count: 0</li>
                  <li>Retrieval Method: Hybrid (BM25 + Vector)</li>
                  <li>Sources Checked: 0</li>
                  <li>Contradictions: None</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Info panel */}
      <div className="rounded-xl border bg-blue-50 p-6">
        <h3 className="text-sm font-semibold text-blue-900">
          How Evidence-Grounded Search Works
        </h3>
        <ol className="mt-3 space-y-2 text-xs text-blue-800">
          <li>1. Your query is classified by intent and jurisdiction</li>
          <li>2. Lexical matches retrieved via Elasticsearch (BM25)</li>
          <li>3. Semantic matches retrieved via Qdrant (vector search)</li>
          <li>4. Knowledge graph relationships checked via Neo4j</li>
          <li>5. Results filtered by trust tier, date, and geography</li>
          <li>6. Cross-source corroboration and contradiction detection</li>
          <li>7. Answer generated only from verified retrieved evidence</li>
          <li>8. Citations, timestamps, and confidence scores attached</li>
        </ol>
      </div>
    </div>
  );
}
