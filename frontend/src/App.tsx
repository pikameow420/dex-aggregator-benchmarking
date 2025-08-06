import { useState } from 'react'
import { StatsOverview } from './components/StatsOverview'
import { TradesTable } from './components/TradesTable'

function App() {
  const [selectedChain, setSelectedChain] = useState<string>('all');
  
  return (
    <div className="min-h-screen bg-background flex flex-col w-full">
      {/* Header */}
      <header className="border-b bg-card/50 backdrop-blur supports-[backdrop-filter]:bg-card/50 flex-shrink-0 w-full">
        <div className="container mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold tracking-tight">DEX Aggregator Benchmark</h1>
              <p className="text-muted-foreground text-sm">
                Comprehensive performance analysis across multiple DEX aggregators
              </p>
            </div>
            <div className="text-sm text-muted-foreground">
              Real-time benchmarking platform
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 w-full">
        <div className="container mx-auto px-6 py-8 space-y-8">
          {/* Stats Overview Section */}
          <section>
            <div className="mb-6">
              <h2 className="text-xl font-semibold tracking-tight">Performance Overview</h2>
              <p className="text-muted-foreground">
                Latest benchmark results and provider performance metrics
              </p>
            </div>
            <StatsOverview selectedChain={selectedChain} />
          </section>

          {/* Detailed Results Section */}
          <section>
            <div className="mb-6">
              <h2 className="text-xl font-semibold tracking-tight">Detailed Results</h2>
              <p className="text-muted-foreground">
                Complete trading data with provider times, outputs, and winner analysis
              </p>
            </div>
            <TradesTable selectedChain={selectedChain} onChainChange={setSelectedChain} />
          </section>
        </div>
      </main>

      {/* Footer */}
      <footer className="border-t bg-card/50 backdrop-blur supports-[backdrop-filter]:bg-card/50 flex-shrink-0 w-full">
        <div className="container mx-auto px-6 py-4">
          <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
            <p className="text-sm text-muted-foreground">
              © 2025 DEX Aggregator Benchmark Platform
            </p>
            <div className="flex items-center gap-4 text-sm text-muted-foreground">
              <span>Powered by FastAPI & React</span>
              <span>•</span>
              <span>Real-time DEX Analytics</span>
            </div>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default App
