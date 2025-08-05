import { useQuery } from '@tanstack/react-query';
import { useState, useEffect } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { api } from '@/lib/api';
import type { DetailedTradeResult } from '@/lib/api';

export function TradesTable() {
  const [selectedChain, setSelectedChain] = useState<string>('all');
  const [currentPage, setCurrentPage] = useState(1);
  const pageSize = 50;

  const { data: detailedResults, isLoading, error } = useQuery({
    queryKey: ['detailedResults', selectedChain, currentPage],
    queryFn: () => api.getDetailedResults(
      selectedChain === 'all' ? undefined : selectedChain,
      undefined, // run_id  
      currentPage,
      pageSize
    ),
  });

  const { data: chainPerformance } = useQuery({
    queryKey: ['chainPerformance'],
    queryFn: api.getChainPerformance,
  });

  // Reset to page 1 when chain filter changes
  useEffect(() => {
    setCurrentPage(1);
  }, [selectedChain]);

  // Get available chains for filter
  const availableChains = chainPerformance?.chain_analytics 
    ? Object.keys(chainPerformance.chain_analytics) 
    : [];

  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Detailed Benchmark Results</CardTitle>
          <CardDescription>Loading comprehensive trade data...</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {[...Array(5)].map((_, i) => (
              <div key={i} className="h-12 bg-gray-200 rounded animate-pulse"></div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (error) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Detailed Benchmark Results</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-red-500">Error loading detailed results: {error.message}</p>
        </CardContent>
      </Card>
    );
  }

  const results = detailedResults?.results || [];
  const pagination = detailedResults?.pagination;

  // Format output amounts exactly as they would appear in Excel/CSV
  const formatOutput = (output: string | null) => {
    if (!output) return 'N/A';
    const num = parseFloat(output);
    if (isNaN(num)) return 'N/A';
    
    // Format with appropriate precision - similar to Excel's general number format
    // For large numbers, use fewer decimals; for small numbers, use more
    if (num >= 1000) {
      return num.toLocaleString(undefined, { maximumFractionDigits: 2, minimumFractionDigits: 0 });
    } else if (num >= 1) {
      return num.toLocaleString(undefined, { maximumFractionDigits: 6, minimumFractionDigits: 0 });
    } else {
      // For very small numbers, show more precision
      return num.toLocaleString(undefined, { maximumFractionDigits: 10, minimumFractionDigits: 0 });
    }
  };

  // Format time values
  const formatTime = (time: number | null) => {
    if (!time) return 'N/A';
    return `${time.toFixed(3)}s`;
  };

  // Format USD amounts
  const formatUSD = (amount: number) => {
    return `$${amount.toLocaleString(undefined, { minimumFractionDigits: 0, maximumFractionDigits: 0 })}`;
  };

  // Format output differences with high precision
  const formatDifference = (diff: number | null) => {
    if (diff === null || diff === undefined) return 'N/A';
    if (diff === 0) return '0';
    
    // Use scientific notation for very small differences
    if (Math.abs(diff) < 0.000001) {
      return diff.toExponential(3);
    }
    
    // Use high precision for normal differences
    return diff.toLocaleString(undefined, { 
      maximumFractionDigits: 10, 
      minimumFractionDigits: 0 
    });
  };

  const getWinnerBadgeColor = (winner: string) => {
    const colorMap: Record<string, string> = {
      'GlueX': 'bg-lime-500',
      '0x': 'bg-purple-500', 
      'ODOS': 'bg-blue-500',
      'Enso': 'bg-orange-500',
      '1inch': 'bg-red-500',
      'Liqdswap': 'bg-cyan-500',
      'All Error': 'bg-gray-500'
    };
    return colorMap[winner] || 'bg-gray-400';
  };

  return (
    <Card>
      <CardHeader>
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <CardTitle>Detailed Benchmark Results</CardTitle>
            <CardDescription>
              Complete trading data with provider performance, response times, and winner analysis
              {detailedResults && (
                <span className="block mt-1">
                  Run #{detailedResults.run_id} • {new Date(detailedResults.run_date).toLocaleDateString()}
                  {pagination && (
                    <span>
                      • Page {pagination.page} of {pagination.total_pages} 
                      • {pagination.total_items} total trades
                    </span>
                  )}
                </span>
              )}
            </CardDescription>
          </div>
          
          <div className="flex gap-2">
            <Select value={selectedChain} onValueChange={setSelectedChain}>
              <SelectTrigger className="w-40 text-white">
                <SelectValue placeholder="Filter by chain" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all" className="text-white">All Chains</SelectItem>
                {availableChains.map((chain) => (
                  <SelectItem key={chain} value={chain}>
                    Chain {chain}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>
        </div>
      </CardHeader>
      
      <CardContent>
        <div className="overflow-x-auto">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead className="w-16">Chain</TableHead>
                <TableHead className="min-w-32">Trading Pair</TableHead>
                <TableHead className="w-24">Amount USD</TableHead>
                <TableHead className="w-20">GlueX Time</TableHead>
                <TableHead className="w-20">0x Time</TableHead>
                <TableHead className="w-20">ODOS Time</TableHead>
                <TableHead className="w-20">Enso Time</TableHead>
                <TableHead className="w-20">1inch Time</TableHead>
                <TableHead className="w-20">Liqdswap Time</TableHead>
                <TableHead className="w-32">GlueX Output</TableHead>
                <TableHead className="w-32">0x Output</TableHead>
                <TableHead className="w-32">ODOS Output</TableHead>
                <TableHead className="w-32">Enso Output</TableHead>
                <TableHead className="w-32">1inch Output</TableHead>
                <TableHead className="w-32">Liqdswap Output</TableHead>
                <TableHead className="w-28">Output Diff</TableHead>
                <TableHead className="w-24">Winner</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {results.map((result: DetailedTradeResult, index: number) => (
                <TableRow key={index} className="hover:bg-muted/50">
                  <TableCell className="font-mono text-sm">{result.chain}</TableCell>
                  <TableCell className="font-medium text-sm">{result.trading_pair}</TableCell>
                  <TableCell className="text-right font-medium">{formatUSD(result.amount_usd)}</TableCell>
                  <TableCell className="text-right text-sm font-mono">{formatTime(result.gluex_time)}</TableCell>
                  <TableCell className="text-right text-sm font-mono">{formatTime(result.zerox_time)}</TableCell>
                  <TableCell className="text-right text-sm font-mono">{formatTime(result.odos_time)}</TableCell>
                  <TableCell className="text-right text-sm font-mono">{formatTime(result.enso_time)}</TableCell>
                  <TableCell className="text-right text-sm font-mono">{formatTime(result["1inch_time"])}</TableCell>
                  <TableCell className="text-right text-sm font-mono">{formatTime(result.liqdswap_time)}</TableCell>
                  <TableCell className="text-right text-xs font-mono">{formatOutput(result.gluex_output)}</TableCell>
                  <TableCell className="text-right text-xs font-mono">{formatOutput(result.zerox_output)}</TableCell>
                  <TableCell className="text-right text-xs font-mono">{formatOutput(result.odos_output)}</TableCell>
                  <TableCell className="text-right text-xs font-mono">{formatOutput(result.enso_output)}</TableCell>
                  <TableCell className="text-right text-xs font-mono">{formatOutput(result["1inch_output"])}</TableCell>
                  <TableCell className="text-right text-xs font-mono">{formatOutput(result.liqdswap_output)}</TableCell>
                  <TableCell className="text-right text-sm font-mono">
                    {formatDifference(result.output_diff)}
                  </TableCell>
                  <TableCell>
                    <Badge 
                      variant="secondary" 
                      className={`text-white ${getWinnerBadgeColor(result.winner)}`}
                    >
                      {result.winner}
                    </Badge>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </div>
        
        {/* Pagination Controls */}
        {pagination && pagination.total_pages > 1 && (
          <div className="flex items-center justify-between mt-6 pt-4 border-t">
            <div className="text-sm text-muted-foreground">
              Showing {((pagination.page - 1) * pagination.page_size) + 1} to{' '}
              {Math.min(pagination.page * pagination.page_size, pagination.total_items)} of{' '}
              {pagination.total_items} trades
            </div>
            
            <div className="flex items-center gap-2">
              <Button
                variant="outline"
                size="sm"
                disabled={!pagination.has_prev}
                onClick={() => setCurrentPage(p => p - 1)}
              >
                Previous
              </Button>
              
              <div className="flex items-center gap-1">
                {/* Show page numbers */}
                {Array.from({ length: Math.min(5, pagination.total_pages) }, (_, i) => {
                  const pageNum = Math.max(1, pagination.page - 2) + i;
                  if (pageNum > pagination.total_pages) return null;
                  
                  return (
                    <Button
                      key={pageNum}
                      variant={pageNum === pagination.page ? "default" : "outline"}
                      size="sm"
                      onClick={() => setCurrentPage(pageNum)}
                    >
                      {pageNum}
                    </Button>
                  );
                })}
              </div>
              
              <Button
                variant="outline"
                size="sm"
                disabled={!pagination.has_next}
                onClick={() => setCurrentPage(p => p + 1)}
              >
                Next
              </Button>
            </div>
          </div>
        )}
        
        {results.length === 0 && !isLoading && (
          <div className="text-center py-8 text-muted-foreground">
            No detailed results available for the selected criteria.
          </div>
        )}
      </CardContent>
    </Card>
  );
} 