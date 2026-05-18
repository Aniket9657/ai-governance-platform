/**
 * Shared TypeScript types for the governance platform frontend.
 */

export type TrustTier = "high" | "medium" | "low";

export type ProjectStatus =
  | "planned"
  | "in_progress"
  | "completed"
  | "delayed"
  | "stalled"
  | "unknown";

export type ProcessingStatus =
  | "pending"
  | "processing"
  | "completed"
  | "failed"
  | "quarantined";

export type DocumentType =
  | "tender"
  | "rti"
  | "cag_report"
  | "gazette"
  | "budget"
  | "notice";

export interface Project {
  id: string;
  project_id: string | null;
  name: string;
  scheme: string | null;
  sector: string | null;
  ministry: string | null;
  department: string | null;
  state: string | null;
  district: string | null;
  constituency: string | null;
  status: ProjectStatus;
  completion_percentage: number | null;
  start_date: string | null;
  expected_completion_date: string | null;
  actual_completion_date: string | null;
  revised_completion_date: string | null;
  executing_agency: string | null;
  latitude: number | null;
  longitude: number | null;
  geo_verified: boolean;
  description: string | null;
  confidence_score: number;
  verified: boolean;
  version: number;
  created_at: string;
  updated_at: string;
  budgets: Budget[];
  milestones: Milestone[];
  tenders: Tender[];
}

export interface Budget {
  id: string;
  budget_type: string;
  amount: number;
  currency: string;
  financial_year: string | null;
  funding_source: string | null;
  central_share: number | null;
  state_share: number | null;
  released_amount: number | null;
  expenditure: number | null;
  confidence_score: number;
  verified: boolean;
}

export interface Milestone {
  id: string;
  name: string;
  description: string | null;
  target_date: string | null;
  actual_date: string | null;
  status: string;
  completion_percentage: number | null;
}

export interface Tender {
  id: string;
  tender_id: string | null;
  title: string;
  tender_type: string | null;
  estimated_value: number | null;
  awarded_value: number | null;
  currency: string;
  publish_date: string | null;
  closing_date: string | null;
  award_date: string | null;
  status: string;
  confidence_score: number;
  verified: boolean;
}

export interface Document {
  id: string;
  filename: string;
  original_filename: string;
  mime_type: string;
  file_size: number;
  checksum_sha256: string;
  processing_status: ProcessingStatus;
  ocr_required: boolean;
  ocr_confidence: number | null;
  parser_used: string | null;
  page_count: number | null;
  language: string | null;
  document_type: DocumentType | null;
  trust_tier: TrustTier;
  created_at: string;
  processed_at: string | null;
}

export interface Source {
  id: string;
  name: string;
  url: string | null;
  source_type: string;
  trust_tier: TrustTier;
  trust_score: number;
  fetch_method: string | null;
  category: string | null;
  description: string | null;
  last_fetched_at: string | null;
  is_active: boolean;
  created_at: string;
}

export interface Citation {
  source_name: string;
  source_url: string | null;
  document_id: string | null;
  page_number: number | null;
  section: string | null;
  trust_tier: TrustTier;
  confidence_score: number;
  excerpt: string | null;
}

export interface QueryResponse {
  query: string;
  answer: string;
  confidence: number;
  citations: Citation[];
  contradictions: ContradictionFlag[];
  retrieval_method: string;
  evidence_count: number;
  trust_context: string;
  disclaimer: string | null;
}

export interface ContradictionFlag {
  field: string;
  source_a: string;
  value_a: string;
  source_b: string;
  value_b: string;
  description: string;
}
