"use client";

import { useState } from "react";

export default function DocumentsPage() {
  const [dragActive, setDragActive] = useState(false);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Document Explorer</h1>
        <p className="mt-1 text-sm text-gray-500">
          Upload, process, and explore government documents with full provenance
          tracking
        </p>
      </div>

      {/* Upload area */}
      <div
        className={`rounded-xl border-2 border-dashed p-8 text-center transition-colors ${
          dragActive
            ? "border-primary-500 bg-primary-50"
            : "border-gray-300 bg-white"
        }`}
        onDragOver={(e) => {
          e.preventDefault();
          setDragActive(true);
        }}
        onDragLeave={() => setDragActive(false)}
        onDrop={(e) => {
          e.preventDefault();
          setDragActive(false);
        }}
      >
        <svg
          className="mx-auto h-12 w-12 text-gray-400"
          fill="none"
          viewBox="0 0 24 24"
          strokeWidth={1.5}
          stroke="currentColor"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5m-13.5-9L12 3m0 0 4.5 4.5M12 3v13.5"
          />
        </svg>
        <p className="mt-2 text-sm font-medium text-gray-900">
          Upload Official Documents
        </p>
        <p className="mt-1 text-xs text-gray-500">
          PDF, PNG, JPEG, TIFF, CSV, XLSX up to 100MB
        </p>
        <p className="mt-3 text-xs text-gray-400">
          All uploads pass through the Document Security Gateway: MIME
          verification, antivirus scanning, metadata sanitization, and prompt
          injection detection.
        </p>
        <button className="mt-4 rounded-lg bg-primary-600 px-4 py-2 text-sm font-medium text-white hover:bg-primary-700">
          Select Files
        </button>
      </div>

      {/* Filters */}
      <div className="flex gap-3">
        <select className="rounded-lg border border-gray-300 px-3 py-2 text-sm">
          <option value="">All Types</option>
          <option value="tender">Tender</option>
          <option value="rti">RTI Response</option>
          <option value="cag_report">CAG Report</option>
          <option value="gazette">Gazette</option>
          <option value="budget">Budget Document</option>
          <option value="notice">Notice</option>
        </select>
        <select className="rounded-lg border border-gray-300 px-3 py-2 text-sm">
          <option value="">All Trust Tiers</option>
          <option value="high">High Trust</option>
          <option value="medium">Medium Trust</option>
          <option value="low">Low Trust</option>
        </select>
        <select className="rounded-lg border border-gray-300 px-3 py-2 text-sm">
          <option value="">All Statuses</option>
          <option value="pending">Pending</option>
          <option value="processing">Processing</option>
          <option value="completed">Completed</option>
          <option value="failed">Failed</option>
          <option value="quarantined">Quarantined</option>
        </select>
      </div>

      {/* Document list */}
      <div className="rounded-xl border bg-white shadow-sm">
        <div className="p-12 text-center">
          <svg
            className="mx-auto h-16 w-16 text-gray-300"
            fill="none"
            viewBox="0 0 24 24"
            strokeWidth={1.5}
            stroke="currentColor"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m2.25 0H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"
            />
          </svg>
          <p className="mt-3 text-sm font-medium text-gray-900">
            No documents uploaded yet
          </p>
          <p className="mt-1 text-xs text-gray-500">
            Upload official PDFs, RTI responses, CAG reports, tenders, and
            other government documents to build the evidence base.
          </p>
        </div>
      </div>
    </div>
  );
}
