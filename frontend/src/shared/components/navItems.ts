import {
  AdminPricesIcon,
  AdvisorIcon,
  ChartIcon,
  CodesIcon,
  CooperativesIcon,
  DecisionIcon,
  ExchangeIcon,
  ForecastIcon,
  MessagesIcon,
  ParticipantsIcon,
  PriceIcon,
} from "../motion/icons";
import { texts } from "../texts/es";

/** Pantallas del caficultor: barra inferior (celular) y menú lateral (PC). */
export const MAIN_ITEMS = [
  { to: "/", label: texts.nav.live, Icon: PriceIcon },
  { to: "/grafico", label: texts.nav.chart, Icon: ChartIcon },
  { to: "/vender", label: texts.nav.decision, Icon: DecisionIcon },
  { to: "/pronostico", label: texts.nav.forecast, Icon: ForecastIcon },
  { to: "/asesor", label: texts.nav.advisor, Icon: AdvisorIcon },
];

/** Pantallas del equipo (todas protegidas con RequireAdmin en App.tsx). */
export const TEAM_ITEMS = [
  { to: "/equipo", label: texts.admin.tabPrices, Icon: AdminPricesIcon },
  { to: "/equipo/cooperativas", label: texts.cooperatives.tab, Icon: CooperativesIcon },
  { to: "/equipo/codigos", label: texts.codes.tab, Icon: CodesIcon },
  { to: "/equipo/participantes", label: texts.participants.tab, Icon: ParticipantsIcon },
  { to: "/equipo/bolsa", label: texts.priceLog.tab, Icon: ExchangeIcon },
  { to: "/equipo/mensajes", label: texts.support.tab, Icon: MessagesIcon },
];
