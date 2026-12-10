import { NavLink } from "react-router-dom";
import { TEAM_ITEMS } from "../../shared/components/navItems";
import { texts } from "../../shared/texts/es";

/** Pestañas del área del equipo, con su ícono para encontrarlas de un vistazo. */
export function AdminTabs() {
  return (
    <nav className="admin-tabs" aria-label={texts.admin.nav}>
      {TEAM_ITEMS.map(({ to, label, Icon }) => (
        <NavLink key={to} to={to} end className="admin-tabs__link">
          <Icon />
          <span>{label}</span>
        </NavLink>
      ))}
    </nav>
  );
}
