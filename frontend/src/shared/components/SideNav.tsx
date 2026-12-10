import { NavLink } from "react-router-dom";
import { HelpIcon } from "../motion/icons";
import { texts } from "../texts/es";
import { MAIN_ITEMS, TEAM_ITEMS } from "./navItems";
import { Brand } from "./Brand";

/**
 * Navegación lateral para PC y tablet horizontal (≥ 1024 px): las mismas rutas que la barra
 * inferior y, para el equipo, las pestañas de administración. En celular se oculta.
 */
export function SideNav({ isAdmin }: { isAdmin: boolean }) {
  return (
    <aside className="sidenav">
      <Brand />
      <nav aria-label={texts.nav.main} className="sidenav__nav">
        <p className="sidenav__group">{texts.nav.general}</p>
        {MAIN_ITEMS.map(({ to, label, Icon }) => (
          <NavLink key={to} to={to} end className="sidenav__link">
            <Icon />
            <span>{label}</span>
          </NavLink>
        ))}
        {!isAdmin && (
          <NavLink to="/ayuda" end className="sidenav__link">
            <HelpIcon />
            <span>{texts.support.nav}</span>
          </NavLink>
        )}
        {isAdmin && (
          <>
            <p className="sidenav__group">{texts.nav.team}</p>
            {TEAM_ITEMS.map(({ to, label, Icon }) => (
              <NavLink key={to} to={to} end className="sidenav__link">
                <Icon />
                <span>{label}</span>
              </NavLink>
            ))}
          </>
        )}
      </nav>
    </aside>
  );
}
