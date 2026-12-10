import type { CoffeeType, LocalPriceObservation } from "../../shared/api/types";

/**
 * Último precio que pagó cada comprador por un tipo de café (el más reciente primero), en la
 * calidad de referencia (regular o sin registrar): la misma que usa el estimado en Jaén.
 */
export function latestByCooperative(
  observations: LocalPriceObservation[],
  coffeeType: CoffeeType,
): LocalPriceObservation[] {
  const latest = new Map<string, LocalPriceObservation>();
  for (const item of observations) {
    if (item.coffee_type !== coffeeType) continue;
    if (item.quality && item.quality !== "regular") continue;
    const current = latest.get(item.cooperative);
    if (!current || item.observed_at > current.observed_at) latest.set(item.cooperative, item);
  }
  return [...latest.values()].sort((a, b) => b.observed_at.localeCompare(a.observed_at));
}
