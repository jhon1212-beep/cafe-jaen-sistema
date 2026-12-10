import { motion } from "framer-motion";
import { NavLink } from "react-router-dom";
import { texts } from "../texts/es";
import { MAIN_ITEMS } from "./navItems";

/** Navegación inferior: cualquier pantalla está a un solo toque (RNF02). */
export function BottomNav() {
  return (
    <nav className="bottom-nav" aria-label={texts.nav.main}>
      <div className="bottom-nav__inner">
        {MAIN_ITEMS.map(({ to, label, Icon }) => (
          <NavLink key={to} to={to} end className="bottom-nav__item">
            {({ isActive }) => (
              <>
                {/* El fondo de la pestaña activa se desliza a la pestaña tocada */}
                {isActive && (
                  <motion.span
                    layoutId="bottom-nav-pill"
                    className="bottom-nav__pill"
                    transition={{ type: "spring", stiffness: 420, damping: 36 }}
                  />
                )}
                <Icon />
                <span className="bottom-nav__label">{label}</span>
              </>
            )}
          </NavLink>
        ))}
      </div>
    </nav>
  );
}
