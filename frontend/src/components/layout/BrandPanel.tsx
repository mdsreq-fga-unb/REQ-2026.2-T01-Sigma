import { IconCheck } from "@/components/ui/Icons";
import { Cloud } from "./Cloud";
import { Logo } from "./Logo";
import styles from "./BrandPanel.module.css";

const DESTAQUES = [
  ,
  
];

/** Painel institucional (azul escuro) da tela de login. */
export function BrandPanel() {
  return (
    <aside className={styles.panel}>
      <Cloud className={`${styles.cloud} ${styles.cloudTop}`} />
      <Cloud className={`${styles.cloud} ${styles.cloudSmall}`} />
      <Cloud className={`${styles.cloud} ${styles.cloudBottomLeft}`} />
      <Cloud className={`${styles.cloud} ${styles.cloudBottomRight}`} />

      <Logo subtitle="Sistema Integrado de Gestão de Matrículas" />

      <div className={styles.content}>
        <p className={styles.headline}>As fichas da creche, organizadas e seguras em um só lugar.</p>
        <ul className={styles.list}>
          {DESTAQUES.map((item) => (
            <li key={item}>
              <span className={styles.check}>
                <IconCheck size={14} />
              </span>
              {item}
            </li>
          ))}
        </ul>
      </div>

      <p className={styles.footer}>Creche Estação Vida · Águas Lindas de Goiás</p>
    </aside>
  );
}
