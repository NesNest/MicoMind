import style from "./Projects.module.scss";

export default function Projects() {
  return (
    <div className={style["app-container"]}>
      <aside className={style["app-container__sidebar"]}>
        <h2>MicoMind</h2>
        <nav>
          <ul>
            <li>Favoritos</li>
            <li className={style["app-container__sidebar__active"]}>
              En proceso
            </li>
            <li>Terminados</li>
            <li>Recientes</li>
            <li>Papelera</li>
          </ul>
        </nav>
      </aside>

      <main className={style["app-container__main-content"]}>
        <header className={style["app-container__main-content__search-bar"]}>
          <input type="text" placeholder="Search in MicoMind" />
        </header>

        <section
          className={style["app-container__main-content__content-section"]}
        >
          <h3>En proceso</h3>
          <table
            className={
              style[
                "app-container__main-content__content-section__document-table"
              ]
            }
          >
            <thead>
              <tr
                className={
                  style[
                    "app-container__main-content__content-section__document-table__title"
                  ]
                }
              >
                <th>Nombre</th>
                <th>Última visualización</th>
                <th>Propietarios</th>
                <th>Más opciones</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Anotación número 5</td>
                <td>Lo revisaste a las 10:20 AM</td>
                <td>
                  <span
                    className={
                      style[
                        "app-container__main-content__content-section__documents-table__owner-icon"
                      ]
                    }
                  >
                    👤
                  </span>
                </td>
                <td>
                  <span
                    className={
                      style[
                        "app-container__main-content__content-section__documents-table__options"
                      ]
                    }
                  >
                    ⋮
                  </span>
                </td>
              </tr>
              <tr>
                <td>Practica</td>
                <td>Lo revisaste el 5 febrero</td>
                <td>
                  <span
                    className={
                      style[
                        "app-container__main-content__content-section__documents-table__owner-icon"
                      ]
                    }
                  >
                    👤
                  </span>
                </td>
                <td>
                  <span
                    className={
                      style[
                        "app-container__main-content__content-section__documents-table__options"
                      ]
                    }
                  >
                    ⋮
                  </span>
                </td>
              </tr>
            </tbody>
          </table>
        </section>
      </main>
    </div>
  );
}
