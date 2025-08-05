const API_BASE_URL = 'http://127.0.0.1:8000';

// Types for our API responses
export interface ProviderStats {
  total_quotes: number;
  successful_quotes: number;
  error_count: number;
  participation_rate: number;
  win_rate: number;
  average_response_time: number;
  total_wins: number;
}

export interface SummaryResponse {
  run_id: number;
  run_start_time: string;
  provider_stats: Record<string, ProviderStats>;
}

export interface ChainSummaryResponse {
  run_id: number;
  chain: string;
  provider_stats: Record<string, ProviderStats>;
}

export interface BenchmarkRun {
  id: number;
  start_time: string;
  end_time: string;
  trade_count: number;
}

export interface ChainPerformance {
  [chain: string]: {
    total_trades: number;
    provider_wins: Record<string, number>;
    provider_participations: Record<string, number>;
  };
}

// New detailed results interface
export interface DetailedTradeResult {
  chain: string;
  trading_pair: string;
  from_address: string;
  to_address: string;
  amount_usd: number;
  gluex_time: number | null;
  zerox_time: number | null;
  odos_time: number | null;
  enso_time: number | null;
  "1inch_time": number | null;
  liqdswap_time: number | null; 
  gluex_output: string | null;
  zerox_output: string | null;
  odos_output: string | null;
  enso_output: string | null;
  "1inch_output": string | null;
  liqdswap_output: string | null; 
  output_diff: number | null;
  output_diff_usd: number | null;
  winner: string;
}

export interface DetailedResultsResponse {
  run_id: number;
  run_date: string;
  chain_filter: string | null;
  pagination: {
    page: number;
    page_size: number;
    total_items: number;
    total_pages: number;
    has_next: boolean;
    has_prev: boolean;
  };
  results: DetailedTradeResult[];
}

// API functions
export const api = {
  // Get latest summary across all chains
  getSummary: async (): Promise<SummaryResponse> => {
    const response = await fetch(`${API_BASE_URL}/summary/latest`);
    if (!response.ok) {
      throw new Error('Failed to fetch summary');
    }
    return response.json();
  },

  // Get summary for specific chain
  getChainSummary: async (chain: string): Promise<ChainSummaryResponse> => {
    const response = await fetch(`${API_BASE_URL}/summary/chain/${chain}`);
    if (!response.ok) {
      throw new Error(`Failed to fetch summary for chain ${chain}`);
    }
    return response.json();
  },

  // Get all benchmark runs
  getRuns: async (): Promise<BenchmarkRun[]> => {
    const response = await fetch(`${API_BASE_URL}/runs`);
    if (!response.ok) {
      throw new Error('Failed to fetch runs');
    }
    return response.json();
  },

  // Get performance summary (detailed CSV-like data)
  getPerformanceSummary: async () => {
    const response = await fetch(`${API_BASE_URL}/analytics/performance-summary`);
    if (!response.ok) {
      throw new Error('Failed to fetch performance summary');
    }
    return response.json();
  },

  // Get chain performance analytics
  getChainPerformance: async (): Promise<{ run_id: number; run_date: string; chain_analytics: ChainPerformance }> => {
    const response = await fetch(`${API_BASE_URL}/analytics/chain-performance`);
    if (!response.ok) {
      throw new Error('Failed to fetch chain performance');
    }
    return response.json();
  },

  // New detailed results endpoint
  getDetailedResults: async (
    chain?: string, 
    runId?: number,
    page: number = 1,
    pageSize: number = 50
  ): Promise<DetailedResultsResponse> => {
    const params = new URLSearchParams();
    if (chain) params.append('chain', chain);
    if (runId) params.append('run_id', runId.toString());
    params.append('page', page.toString());
    params.append('page_size', pageSize.toString());
    
    const response = await fetch(`${API_BASE_URL}/analytics/detailed-results?${params}`);
    if (!response.ok) {
      throw new Error('Failed to fetch detailed results');
    }
    return response.json();
  },

  // Win rates from analytics
  getWinRates: async (chain?: string, runId?: number): Promise<{ run_id: number; run_date: string; provider_analytics: Record<string, ProviderStats>; total_trades_analyzed: number }> => {
    const params = new URLSearchParams();
    if (chain) params.append('chain', chain);
    if (runId) params.append('run_id', runId.toString());
    
    const response = await fetch(`${API_BASE_URL}/analytics/win-rates?${params}`);
    if (!response.ok) {
      throw new Error('Failed to fetch win rates');
    }
    return response.json();
  }
}; 