import { Outlet } from "react-router-dom";
import styles from "./ProjectsLayout.module.scss";
import Header from "../../components/Header/Header";

export default function ProjectLayout() {
  return (
    <>
      <Header />
      <main className={styles["projects-layout"]}>
        <Outlet />
      </main>
    </>
  );
}
