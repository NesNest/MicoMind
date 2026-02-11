import { useContext, useState } from "react";
import styles from "./Header.module.scss";
import Button from "../Button/Button";
import LinkButton from "../Button/ButtonLink";
import { AuthContext } from "../../context/AuthContext";

export default function Header() {
  const [isOpen, setIsOpen] = useState(false);
  const { user } = useContext(AuthContext)!;

  return (
    <header className={styles["header-container"]}>
      <div className={styles.navbrand}>
        <img src="./LogoMindMywhiteveiolet.png" alt="MicoMind Logo" />
        <h1>MicoMind</h1>
      </div>

      <h1>{user?.name ? "Bienvenido " + user.name : "Guest"}</h1>

      {!user ? (
        <div className={styles.navbuttons}>
          <Button variant="mcm-signin">Sign In</Button>
          <LinkButton to="/login">Login</LinkButton>
        </div>
      ) : (
        <LinkButton to="/projects">Proyectos</LinkButton>
      )}

      <button className={styles.burger} onClick={() => setIsOpen(!isOpen)}>
        ☰
      </button>

      <div className={`${styles.mobileMenu} ${isOpen ? styles.open : ""}`}>
        {!user ? (
          <>
            <Button variant="mcm-signin">Sign In</Button>
            <LinkButton to="/login">Login</LinkButton>
          </>
        ) : (
          <LinkButton to="/projects">Proyectos</LinkButton>
        )}
      </div>
    </header>
  );
}
