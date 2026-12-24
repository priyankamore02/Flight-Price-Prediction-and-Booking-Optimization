import { useState } from "react";

type MethodResult = {
  best_day: number;
  best_price: number;
  runtime_ms: number;
};

type OptimizeResponse = {
  prices: number[];
  greedy: MethodResult;
  simulated_annealing: MethodResult;
  meta: {
    source: string;
    destination: string;
    airline?: string | null;
    departure_date?: string | null;
    max_days: number;
  };
};

export default function App() {
  const [source, setSource] = useState("Delhi");
const [destination, setDestination] = useState("Mumbai");
const [airline, setAirline] = useState("Indigo");
const [departureDate, setDepartureDate] = useState("2025-12-20");
const [maxDaysBefore, setMaxDaysBefore] = useState(30);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<OptimizeResponse | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const res = await fetch("http://localhost:8000/optimize", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          source,
          destination,
          airline,
          departure_date: departureDate,
          max_days: maxDaysBefore,
        }),
      });

      if (!res.ok) {
        throw new Error(`Backend error: ${res.status}`);
      }

      const data: OptimizeResponse = await res.json();
      setResult(data);
    } catch (err: any) {
      console.error(err);
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="card">
        <h1 style={{ marginTop: 0, marginBottom: "0.5rem" }}>
          ✈️ Flight Booking Window Optimizer
        </h1>
        <p className="subtext" style={{ marginBottom: "1.5rem" }}>
          Explore how ticket prices change with days-before-departure and compare
          Greedy vs Simulated Annealing for the optimal booking day.
        </p>

        <form onSubmit={handleSubmit}>
          <div className="input-row">
            <div>
             <label>
              Source City
              <select
                value={source}
                onChange={(e) => setSource(e.target.value)}
                required
              >
    <option value="Delhi">Delhi</option>
  </select>
</label>
            </div>
            <div>
              <label>
                Destination City
                <select
                  value={destination}
                  onChange={(e) => setDestination(e.target.value)}
                  required
                >
                  <option value="Mumbai">Mumbai</option>
                  <option value="Bangalore">Bangalore</option>
                </select>
              </label>
            </div>
            <div>
              <label>
                Airline
                <select
                  value={airline}
                  onChange={(e) => setAirline(e.target.value)}
                  required
                >
                  <option value="AirAsia">AirAsia</option>
                  <option value="Air_India">Air India</option>
                  <option value="GO_FIRST">Go First</option>
                  <option value="Indigo">IndiGo</option>
                  <option value="SpiceJet">SpiceJet</option>
                  <option value="Vistara">Vistara</option>
                </select>
              </label>
            </div>
            <div>
              <label>
                Departure Date
                <input
                  type="date"
                  value={departureDate}
                  onChange={(e) => setDepartureDate(e.target.value)}
                />
              </label>
            </div>
            <div>
              <label>
                Max days before
                <input
                  type="number"
                  value={maxDaysBefore}
                  onChange={(e) =>
                      setMaxDaysBefore(Number(e.target.value) || 30)
                    }
                    min={10}
                    max={49}
                />
              </label>
            </div>
          </div>

          <button type="submit" disabled={loading}>
            {loading ? "Optimizing..." : "Run Optimization"}
          </button>
        </form>

        {error && (
          <p style={{ color: "#fca5a5", marginTop: "1rem" }}>
            ⚠️ {error}
          </p>
        )}

        {result && (
          <>
            <div className="results-grid">
              <div className="metric-card">
                <div className="metric-title">Greedy Global Minimum</div>
                <div className="metric-value">
                  Day {result.greedy.best_day}
                </div>
                <div className="subtext">
                  Price: ${result.greedy.best_price.toFixed(2)} <br />
                  Runtime: {result.greedy.runtime_ms.toFixed(2)} ms
                </div>
              </div>

              <div className="metric-card">
                <div className="metric-title">Simulated Annealing</div>
                <div className="metric-value">
                  Day {result.simulated_annealing.best_day}
                </div>
                <div className="subtext">
                  Price: ${result.simulated_annealing.best_price.toFixed(2)}{" "}
                  <br />
                  Runtime: {result.simulated_annealing.runtime_ms.toFixed(2)} ms
                </div>
              </div>

              <div className="metric-card">
                <div className="metric-title">Route</div>
                <div className="metric-value" style={{ fontSize: "1.1rem" }}>
                  {result.meta.source} → {result.meta.destination}
                </div>
                <div className="subtext">
                  Airline: {result.meta.airline || "Any"} <br />
                  Departure: {result.meta.departure_date || "N/A"} <br />
                  Window: 1–{result.meta.max_days} days before
                </div>
              </div>
            </div>

            <h3 style={{ marginTop: "2rem" }}>Price curve (sample)</h3>

            <div style={{ maxHeight: "260px", overflowY: "auto" }}>
              <table>
                <thead>
                  <tr>
                    <th>Day Before Departure</th>
                    <th>Price ($)</th>
                  </tr>
                </thead>
                <tbody>
                  {result.prices.map((price, idx) => (
                    <tr key={idx}>
                      <td>{idx + 1}</td>
                      <td>
                        ${price.toFixed(2)}
                        {idx + 1 === result.greedy.best_day && (
                          <span style={{ color: "#22c55e", marginLeft: 6 }}>
                            • Greedy min
                          </span>
                        )}
                        {idx + 1 === result.simulated_annealing.best_day && (
                          <span style={{ color: "#38bdf8", marginLeft: 6 }}>
                            • SA best
                          </span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </div>
    </div>
  );
}
