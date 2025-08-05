import { useQuery } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { api } from '@/lib/api';
import type { ProviderStats } from '@/lib/api';

export function StatsOverview() {
  const { data: summaryData, isLoading: summaryLoading, error: summaryError } = useQuery({
    queryKey: ['summary'],
    queryFn: api.getSummary,
  });

  const { data: winRatesData, isLoading: winRatesLoading, error: winRatesError } = useQuery({
    queryKey: ['winRates'],
    queryFn: () => api.getWinRates(),
  });

  if (summaryLoading || winRatesLoading) {
    return (
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {[...Array(6)].map((_, i) => (
          <Card key={i} className="animate-pulse">
            <CardHeader>
              <div className="h-4 bg-gray-200 rounded w-3/4"></div>
              <div className="h-3 bg-gray-200 rounded w-1/2"></div>
            </CardHeader>
            <CardContent>
              <div className="h-8 bg-gray-200 rounded w-1/4 mb-2"></div>
              <div className="h-3 bg-gray-200 rounded w-full"></div>
            </CardContent>
          </Card>
        ))}
      </div>
    );
  }

  if (summaryError || winRatesError) {
    return (
      <Card className="col-span-full">
        <CardContent className="pt-6">
          <p className="text-red-500">
            Error loading data: {summaryError?.message || winRatesError?.message}
          </p>
        </CardContent>
      </Card>
    );
  }

  // Use win rates data as primary source, fallback to summary
  const providerData = winRatesData?.provider_analytics || summaryData?.provider_stats || {};
  const runInfo = winRatesData || summaryData;

  // Calculate overall stats
  const totalTrades = winRatesData?.total_trades_analyzed || 0;
  const totalProviders = Object.keys(providerData).length;

  // Find top performer by win rate
  const topPerformer = Object.entries(providerData).reduce((top, [provider, stats]) => {
    const winRate = (stats as ProviderStats).win_rate || 0;
    return winRate > (top.winRate || 0) ? { provider, winRate } : top;
  }, { provider: 'N/A', winRate: 0 });

  return (
    <div className="space-y-6">
      {/* Overall Stats Header */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Total Trades</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{totalTrades.toLocaleString()}</div>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Active Providers</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{totalProviders}</div>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Top Performer</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{topPerformer.provider}</div>
            <p className="text-xs text-muted-foreground">{topPerformer.winRate.toFixed(1)}% win rate</p>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Last Updated</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-sm font-medium">
              {runInfo?.run_date ? new Date(runInfo.run_date).toLocaleDateString() : 'N/A'}
            </div>
            <p className="text-xs text-muted-foreground">Run #{runInfo?.run_id || 'N/A'}</p>
          </CardContent>
        </Card>
      </div>

      {/* Provider Performance Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {Object.entries(providerData).map(([provider, stats]) => {
          const providerStats = stats as ProviderStats;

          return (
            <Card key={provider} className="relative">
              <CardHeader>
                <div className="flex items-center justify-between">
                  <CardTitle className="text-lg">{provider}</CardTitle>
                  <Badge variant={providerStats.total_wins > 0 ? "default" : "secondary"}>
                    {providerStats.total_wins} wins
                  </Badge>
                </div>
                <CardDescription>
                  DEX Aggregator Performance
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-3">
                <div className="grid grid-cols-2 gap-4 text-sm">
                  <div>
                    <p className="text-muted-foreground">Win Rate</p>
                    <p className="font-semibold text-lg">{providerStats.win_rate?.toFixed(1) || 0}%</p>
                  </div>
                  <div>
                    <p className="text-muted-foreground">Participation</p>
                    <p className="font-semibold text-lg">{providerStats.participation_rate?.toFixed(1) || 0}%</p>
                  </div>
                  <div>
                    <p className="text-muted-foreground">Successful Trades</p>
                    <p className="font-semibold">{providerStats.successful_quotes || 0}/{providerStats.total_quotes || 0}</p>
                  </div>
                  <div>
                    <p className="text-muted-foreground">Avg Response</p>
                    <p className="font-semibold">{providerStats.average_response_time?.toFixed(2) || 0}s</p>
                  </div>
                </div>
                
                <div className="pt-2 border-t">
                  <div className="flex justify-between text-xs text-muted-foreground">
                    <span>Total Quotes: {providerStats.total_quotes || 0}</span>
                    <span>Errors: {providerStats.error_count || 0}</span>
                  </div>
                </div>
              </CardContent>
            </Card>
          );
        })}
      </div>
    </div>
  );
} 