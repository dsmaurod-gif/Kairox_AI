"""Estilos e íconos de Kairox AI (tema lila, superficies claras y un único color de acción)."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Merriweather:wght@700;900&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--prim:#5935C5;--prim-h:#46289F;--medio:#A78BFA;--claro:#CBB9FA;--suave:#EFE9FD;--f3:#F8F6FD;
--b1:#E8DDFB;--b2:#D6C6F6;--tinta:#211747;--txt:#5B5378;--tenue:#70688D;
--ok-f:#DDF5E4;--ok-t:#17612F;--rg-f:#FBE3E8;--rg-t:#8E1F3A;--rg-b:#A12A47;--av-f:#FFF0D9;--av-t:#6B4308;}
html,body,.stApp,[class*="css"]{font-family:'Plus Jakarta Sans',system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--tinta);}
.stApp{background:radial-gradient(900px 520px at 88% -6%,#E7DCFC 0,transparent 62%),radial-gradient(700px 420px at -4% 18%,#EFE8FD 0,transparent 60%),linear-gradient(180deg,#F8F6FD 0,#FFFFFF 1100px);}
[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"],[data-testid="stAppDeployButton"],footer,[class*="viewerBadge"],[class*="StyledThemeBadge"],#MainMenu{display:none!important;}
.block-container{max-width:1680px;padding:.8rem 2.5rem 1.5rem;}
.kx-mono,.kx-num{font-family:'JetBrains Mono',ui-monospace,Consolas,monospace;}
h1,h2,h3,h4{color:var(--tinta);letter-spacing:-.02em;}
p{line-height:1.6;}

/* navegación */
.st-key-nav{background:rgba(255,255,255,.92);border:1.5px solid var(--b1);border-radius:20px;padding:.35rem .9rem;margin-bottom:1.6rem;}
.st-key-nav [data-testid="stHorizontalBlock"]{align-items:center;gap:.25rem;flex-wrap:nowrap;}
.st-key-nav [data-testid="stColumn"]{min-width:0;}
.kx-marca-logo{display:flex;align-items:center;gap:.75rem;height:50px;font-weight:800;font-size:1.5rem;color:var(--tinta);letter-spacing:-.035em;line-height:1;}
.kx-logo-caja{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;flex:none;
  background:linear-gradient(135deg,#7A5AE0 0%,#5935C5 55%,#46289F 100%);box-shadow:0 10px 22px -10px rgba(89,53,197,.75),inset 0 1px 0 rgba(255,255,255,.25);}
.kx-logo-caja .kx-logo{height:22px;gap:3px;}
.kx-logo-caja .kx-logo i{width:6px;background:#fff!important;}
.kx-logo-caja .kx-logo i:nth-child(1){height:9px;opacity:.65;}.kx-logo-caja .kx-logo i:nth-child(2){height:15px;opacity:.85;}.kx-logo-caja .kx-logo i:nth-child(3){height:22px;}
.kx-logo-texto em{font-style:normal;background:linear-gradient(90deg,var(--prim),var(--medio));-webkit-background-clip:text;background-clip:text;color:transparent;}
/* Streamlit da un margen negativo al contenedor de markdown: dentro de la barra se anula para centrar el logo */
.st-key-nav [data-testid="stMarkdown"],.st-key-nav [data-testid="stMarkdownContainer"],.st-key-nav [data-testid="stElementContainer"]{margin:0!important;}
.st-key-nav [data-testid="stColumn"]>[data-testid="stVerticalBlock"]{justify-content:center;}
.kx-logo{display:flex;align-items:flex-end;gap:3px;height:26px;}
.kx-logo i{display:block;width:7px;border-radius:3px;background:var(--prim);}
.kx-logo i:nth-child(1){height:11px;background:var(--claro);}.kx-logo i:nth-child(2){height:18px;background:var(--medio);}.kx-logo i:nth-child(3){height:26px;}
.st-key-nav .stButton>button{border:none;background:transparent;color:var(--tinta);font-weight:600;min-height:44px;border-radius:0;
  border-bottom:3px solid transparent;box-shadow:none;padding:0 .4rem;}
.st-key-nav .stButton>button:hover{color:var(--prim);background:transparent;}
.st-key-nav [class*="st-key-nav_on_"] button{color:var(--prim);border-bottom-color:var(--prim);font-weight:700;}

/* tarjetas y bloques */
.kx-card{background:#fff;box-shadow:0 10px 30px -22px rgba(89,53,197,.45);border:1.5px solid var(--b1);border-radius:20px;padding:1.2rem 1.4rem;margin:.5rem 0;}
.kx-card h3,.kx-panel h3{font-size:1.1rem;font-weight:700;margin:0 0 .4rem;}
.kx-panel{background:var(--f3);border:1.5px solid var(--b1);border-radius:22px;padding:1.3rem 1.5rem;margin:.6rem 0;}
.kx-sub{color:var(--txt);font-size:.92rem;margin:.1rem 0 .8rem;}
.kx-nota{color:var(--tenue);font-size:.83rem;line-height:1.5;}
.kx-sobre{font-family:'JetBrains Mono',monospace;font-size:.72rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--prim);margin:0 0 .4rem;}
.kx-h1{font-size:clamp(2rem,4.6vw,3.3rem);font-weight:800;line-height:1.08;letter-spacing:-.035em;margin:.2rem 0 .8rem;}
.kx-h1 em{font-style:normal;background:linear-gradient(90deg,var(--prim),var(--medio));-webkit-background-clip:text;background-clip:text;color:transparent;}
.kx-h2{font-size:clamp(1.5rem,3vw,2.1rem);font-weight:800;letter-spacing:-.03em;margin:2.4rem 0 .3rem;}
.kx-lead{color:var(--txt);font-size:1.1rem;line-height:1.65;max-width:36rem;}
.kx-chip{display:inline-flex;align-items:center;gap:.4rem;background:var(--suave);color:var(--prim);border-radius:999px;padding:.3rem .85rem;font-weight:600;font-size:.82rem;}
.kx-icono{width:44px;height:44px;border-radius:14px;background:var(--suave);color:var(--prim);display:grid;place-items:center;flex:none;}
.kx-icono svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;}
.kx-trio{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin:1rem 0;}
.kx-trio .kx-card{margin:0;}
.kx-feat{display:flex;gap:.9rem;align-items:flex-start;}
.kx-feat b{display:block;font-size:1rem;margin-bottom:.15rem;}
.kx-feat span{color:var(--txt);font-size:.9rem;line-height:1.5;}
.kx-paso-n{font-family:'JetBrains Mono',monospace;color:var(--prim);font-weight:700;font-size:.8rem;}
.kx-card h4{font-size:1.02rem;font-weight:700;margin:.35rem 0 .3rem;}
.kx-card p.t{color:var(--txt);font-size:.9rem;margin:0;}
.kx-cifras{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem;margin:1rem 0;}
.kx-cifra{background:#fff;border:1.5px solid var(--b1);border-radius:20px;padding:1rem 1.2rem;}
.kx-cifra b{display:block;font-size:2rem;font-weight:800;color:var(--prim);letter-spacing:-.03em;line-height:1.1;}
.kx-cifra span{color:var(--txt);font-size:.85rem;}

/* hero */
.kx-hero{display:grid;grid-template-columns:1.1fr .9fr;gap:2rem;align-items:center;padding:1rem 0 .5rem;}
@media (max-width:860px){.kx-hero{grid-template-columns:1fr;}}
.kx-equipo{background:var(--tinta);border-radius:22px;padding:14px;box-shadow:0 24px 50px -22px rgba(71,41,154,.55);}
.kx-pantalla{background:#fff;border-radius:14px;padding:1.1rem 1.2rem 1.4rem;}
.kx-pantalla .tt{font-weight:700;font-size:.85rem;margin-bottom:.8rem;}
.kx-pantalla .fila{display:flex;align-items:center;gap:1.1rem;flex-wrap:wrap;}
.kx-lineas i{display:block;height:9px;border-radius:99px;background:var(--suave);margin:.5rem 0;width:150px;}
.kx-lineas i:nth-child(2){width:120px}.kx-lineas i:nth-child(3){width:90px}
.kx-pie-ilus{text-align:center;color:var(--tenue);font-size:.75rem;margin-top:.6rem;}

/* avisos */
.kx-aviso{background:var(--av-f);border:1px solid #F5D9A8;color:var(--av-t);border-radius:14px;padding:.6rem .9rem;margin:.35rem 0;font-size:.9rem;}
.kx-bloqueo{background:var(--rg-f);border:1px solid var(--rg-b);color:var(--rg-t);border-radius:14px;padding:.6rem .9rem;margin:.35rem 0;font-size:.9rem;font-weight:600;}

/* analizar: pasos 1 Datos / 2 Resultado (botones) */
.st-key-pasos{margin:.2rem 0 .4rem;}
.st-key-pasos .stButton>button{border-radius:999px;background:var(--suave);border:1.5px solid transparent;color:var(--tinta);font-weight:700;}
.st-key-pasos .stButton>button:hover{border-color:var(--prim);color:var(--prim);background:var(--suave);}
.st-key-pasos [class*="st-key-paso_on_"] button{background:var(--prim);color:#fff;box-shadow:0 10px 22px -12px rgba(89,53,197,.8);}
.st-key-pasos [class*="st-key-paso_on_"] button p{color:#fff;}
.st-key-pasos .stButton>button:disabled{background:#F1EEF8;border-color:transparent;color:#9C95B5;}

/* analizar: aire entre bloques */
.block-container:has(.kx-pagina-analizar) [data-testid="stVerticalBlock"],.block-container:has(.kx-pagina-modelo) [data-testid="stVerticalBlock"]{gap:1.4rem;}
.block-container:has(.kx-pagina-analizar) .st-key-nav [data-testid="stVerticalBlock"]{gap:.5rem;}
.block-container:has(.kx-pagina-analizar) [data-testid="stTabs"] [role="tabpanel"]{padding-top:1rem;}
.block-container:has(.kx-pagina-analizar) [data-testid="stVerticalBlockBorderWrapper"]>div{padding:.4rem .4rem;}
.block-container:has(.kx-pagina-analizar) .kx-card,.block-container:has(.kx-pagina-analizar) .kx-leer{margin:0;padding:1.5rem 1.7rem;}
.block-container:has(.kx-pagina-analizar) .kx-panel{margin:.4rem 0;padding:1.6rem 1.8rem;}
.block-container:has(.kx-pagina-analizar) .kx-aviso,.block-container:has(.kx-pagina-analizar) .kx-bloqueo{margin:0;}
.block-container:has(.kx-pagina-analizar) .kx-var{margin:1rem 0;}
.block-container:has(.kx-pagina-analizar) .kx-fila{padding:.7rem 0;}
.block-container:has(.kx-pagina-analizar) [data-testid="stExpander"]{margin-top:.6rem;}
.kx-h1-analizar{margin:.6rem 0 .4rem;}
.kx-origen{margin:0;}

/* analizar: título y opciones de carga centrados; botón de análisis centrado */
.block-container:has(.kx-pagina-analizar) .kx-h1-analizar{text-align:center;}
.block-container:has(.kx-pagina-analizar) [data-testid="stTabs"] [role="tablist"]{justify-content:center;}
.kx-centro{text-align:center;margin:0;}

/* resultado: dos columnas (puntaje y explicación | variables); la tarjeta de la derecha iguala la altura de la columna izquierda */
.st-key-res_cols [data-testid="stColumn"]{display:flex;flex-direction:column;}
.st-key-res_cols [data-testid="stColumn"]>[data-testid="stVerticalBlock"]{flex:1 1 auto;}
.st-key-res_cols [data-testid="stColumn"]>[data-testid="stVerticalBlock"]>[data-testid="stElementContainer"]:last-child{flex:1 1 auto;display:flex;flex-direction:column;}
.st-key-res_cols [data-testid="stColumn"]>[data-testid="stVerticalBlock"]>[data-testid="stElementContainer"]:last-child :is([data-testid="stMarkdown"],[data-testid="stMarkdownContainer"]){flex:1 1 auto;display:flex;flex-direction:column;}
.st-key-res_cols [data-testid="stElementContainer"]:last-child .kx-card{flex:1 1 auto;box-sizing:border-box;}
.st-key-res_cols [data-testid="stMarkdown"]>div,.st-key-res_cols [data-testid="stMarkdownContainer"]{margin:0!important;}
.st-key-res_cols [data-testid="stMarkdown"]>div{flex:1 1 auto;flex-direction:column;align-items:stretch;}
/* «Cómo leer este resultado» a todo el ancho: viñetas en columnas (3 en escritorio, 2 en tableta, 1 en celular) */
.kx-leer ul{column-count:3;column-gap:2.4rem;}
.kx-leer li{break-inside:avoid;margin-bottom:.55rem;}
@media (max-width:1024px){.kx-leer ul{column-count:2;}}
@media (max-width:640px){.kx-leer ul{column-count:1;}}
/* datos: separación entre el último aviso o bloqueo y el botón «Analizar empresa» (solo cuando hay avisos).
   El aviso sobresale 16 px de su contenedor (margen negativo de Streamlit), por eso la separación real era de 6 px. */
.block-container:has(.kx-pagina-analizar) [data-testid="stElementContainer"]:has(.kx-aviso,.kx-bloqueo)+[data-testid="stLayoutWrapper"]{margin-top:1.2rem;}
@media (max-width:640px){
.block-container:has(.kx-pagina-analizar) [data-testid="stElementContainer"]:has(.kx-aviso,.kx-bloqueo)+[data-testid="stLayoutWrapper"]{margin-top:1.5rem;}
/* con avisos, al apilarse, las dos columnas vacías que centran el botón sumaban ~2 rem más de separación */
.block-container:has(.kx-pagina-analizar) [data-testid="stElementContainer"]:has(.kx-aviso,.kx-bloqueo)+[data-testid="stLayoutWrapper"] [data-testid="stHorizontalBlock"]>[data-testid="stColumn"]:not(:has(.st-key-analizar)){display:none;}
}

/* modelo: descripción flotante de cada variable (reutiliza el texto del glosario) */
.kx-var .a .kx-tip{position:relative;cursor:help;font-weight:600;font-size:.92rem;color:var(--tinta);border-bottom:1px dotted var(--medio);}
.kx-var .a .kx-tip-c{display:none;position:absolute;left:0;top:calc(100% + 6px);z-index:50;width:max-content;max-width:min(340px,80vw);
  background:var(--tinta);color:#fff;border-radius:12px;padding:.7rem .9rem;font-size:.8rem;font-weight:500;line-height:1.45;text-align:left;
  box-shadow:0 14px 30px -12px rgba(33,23,71,.55);}
.kx-var .a .kx-tip-c b{display:block;color:#fff;font-weight:700;font-size:.85rem;margin-bottom:.15rem;}
.kx-var .a .kx-tip-c .kx-mono{display:block;color:var(--claro);font-size:.74rem;margin-bottom:.3rem;font-weight:500;}
.kx-var .a .kx-tip:hover .kx-tip-c,.kx-var .a .kx-tip:focus .kx-tip-c,.kx-var .a .kx-tip:focus-within .kx-tip-c{display:block;}

/* modelo (Funcionamiento): cuadros proporcionados y con aire */
.kx-h1-pagina{margin:.6rem 0 .4rem;}
.block-container:has(.kx-pagina-modelo) [data-testid="stTabs"] [role="tabpanel"]{padding-top:1rem;}
.kx-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1.2rem;margin:0 0 1.4rem;}
.kx-kpi{background:#fff;border:1.5px solid var(--b1);border-radius:20px;padding:1.3rem 1.5rem;display:flex;flex-direction:column;gap:.35rem;box-shadow:0 10px 30px -24px rgba(89,53,197,.45);}
.kx-kpi .t{color:var(--txt);font-size:.85rem;font-weight:600;}
.kx-kpi b{font-size:2.2rem;font-weight:800;color:var(--prim);letter-spacing:-.03em;line-height:1.1;}
.kx-kpi .n{color:var(--tenue);font-size:.8rem;}
.block-container:has(.kx-pagina-modelo) .kx-meta{margin:0 0 1.4rem;padding:1.4rem 1.7rem;}
.block-container:has(.kx-pagina-modelo) .kx-meta h3{font-size:1.1rem;margin:0 0 .3rem;}
.kx-dos{gap:1.4rem;margin:0 0 1.4rem;}
.kx-iguales{align-items:stretch;}
.kx-iguales>.kx-card,.kx-iguales>.kx-panel{margin:0;height:100%;box-sizing:border-box;padding:1.5rem 1.7rem;}
.block-container:has(.kx-pagina-modelo) .kx-panel{margin:0;padding:1.5rem 1.7rem;}
.block-container:has(.kx-pagina-modelo) .kx-card{padding:1.5rem 1.7rem;}
.kx-bloque{margin:0 0 1.4rem!important;}
.kx-mat{gap:.7rem;margin-top:.6rem;}
.kx-mat .c{padding:1.1rem .6rem;}
.kx-pasos6{gap:1rem;margin-top:.6rem;}
.kx-pasos6 div{padding:1rem;}
.kx-ficha{margin-top:.4rem;}
.kx-ficha div{padding:.65rem 0;}
@media (max-width:1100px){.kx-kpis{grid-template-columns:repeat(2,minmax(0,1fr));}}
@media (max-width:560px){.kx-kpis{grid-template-columns:1fr;}}

/* indicadores */
.kx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:.9rem;}
.kx-ind{background:#fff;border:1.5px solid var(--b1);border-radius:14px;padding:.75rem .95rem;}
.kx-ind .a{display:flex;justify-content:space-between;gap:.5rem;align-items:baseline;}
.kx-ind small{display:block;color:var(--tenue);font-size:.72rem;line-height:1.3;margin-top:.15rem;}
.kx-ind em{font-style:normal;font-weight:600;font-size:.82rem;line-height:1.25;}
.kx-ind b{font-size:.95rem;color:var(--tinta);}
.kx-cab-panel{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:.5rem;margin-bottom:1.1rem;}
.kx-cab-panel h3{margin:0;}

/* resultado */
.kx-res{display:flex;flex-wrap:wrap;gap:1.4rem;align-items:center;}
.kx-anillo{width:164px;height:164px;border-radius:50%;display:grid;place-items:center;flex:none;background:conic-gradient(var(--c) var(--p),#E8DDFB 0);}
.kx-anillo-i{width:128px;height:128px;border-radius:50%;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;}
.kx-puntaje{font-size:2.3rem;font-weight:800;line-height:1;}
.kx-anillo-i small{color:var(--tenue);font-size:.74rem;margin-top:.25rem;}
.kx-etq{display:inline-flex;align-items:center;gap:.4rem;border-radius:999px;padding:.3rem .9rem;font-weight:700;font-size:1rem;}
.kx-riesgo{background:var(--rg-f);color:var(--rg-t);} .kx-viable{background:var(--ok-f);color:var(--ok-t);}
.kx-barra{position:relative;height:12px;border-radius:999px;background:linear-gradient(90deg,#DDF3E1 50%,#FBE3E8 50%);margin:2.3rem 0 .3rem;}
.kx-punto{position:absolute;top:50%;width:18px;height:18px;border-radius:50%;background:var(--prim);border:3px solid #fff;box-shadow:0 0 0 1.5px var(--prim);transform:translate(-50%,-50%);}
.kx-marca{position:absolute;left:50%;top:-8px;bottom:-8px;width:2px;background:var(--tinta);}
.kx-marca b{position:absolute;top:-22px;left:50%;transform:translateX(-50%);font-size:.75rem;white-space:nowrap;}
.kx-esc{display:flex;justify-content:space-between;color:var(--tenue);font-size:.75rem;}
.kx-var{margin:.7rem 0;}
.kx-var .a{display:flex;justify-content:space-between;gap:.6rem;font-size:.92rem;font-weight:600;flex-wrap:wrap;}
.kx-var .a span{font-weight:500;color:var(--txt);font-size:.82rem;}
.kx-pista{height:9px;border-radius:99px;background:var(--suave);margin:.35rem 0 .2rem;overflow:hidden;}
.kx-pista i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,var(--medio),var(--prim));}
.kx-fila{display:flex;justify-content:space-between;gap:1rem;border-bottom:1px solid var(--b1);padding:.5rem 0;flex-wrap:wrap;font-size:.9rem;}
.kx-fila:last-of-type{border-bottom:none;}
.kx-sube{color:var(--rg-t);font-weight:700;} .kx-baja{color:var(--ok-t);font-weight:700;} .kx-sin{color:var(--tenue);}
.kx-leer{background:var(--suave);border-radius:22px;padding:1.2rem 1.5rem;margin:.5rem 0;}
.kx-leer ul{margin:.4rem 0 0;padding-left:1.1rem;color:var(--txt);font-size:.9rem;line-height:1.6;}
.kx-leer h3{font-size:1.05rem;margin:0;}
.kx-meta{background:var(--av-f);border:1px solid #F5D9A8;border-radius:20px;padding:1.2rem 1.5rem;margin:.6rem 0;color:var(--av-t);}
.kx-meta h3{color:var(--av-t);}
.kx-prog{position:relative;height:12px;border-radius:99px;background:#fff;border:1px solid #F5D9A8;margin:1rem 0 .3rem;}
.kx-prog i{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:var(--prim);}
.kx-prog u{position:absolute;top:-6px;bottom:-6px;width:2px;background:var(--tinta);}
.kx-mat{display:grid;grid-template-columns:auto 1fr 1fr;gap:.5rem;align-items:center;font-size:.8rem;color:var(--txt);}
.kx-mat .c{border-radius:14px;padding:.9rem .5rem;text-align:center;}
.kx-mat .c b{display:block;font-size:1.5rem;font-weight:800;}
.kx-mat .c small{font-size:.74rem;}
.kx-c-ok{background:#E5DAF8;color:var(--tinta);}.kx-c-mal{background:var(--rg-f);color:var(--rg-t);}.kx-c-det{background:var(--prim);color:#fff;}
.kx-tabla,.kx-tabla th,.kx-tabla td{border-left:none!important;border-right:none!important;border-top:none!important;}
.kx-tabla{width:100%;border-collapse:collapse;font-size:.88rem;}
.kx-tabla th{text-align:left;color:var(--tenue);font-weight:500;padding:.45rem .5rem;border-bottom:1.5px solid var(--b1);}
.kx-tabla td{padding:.6rem .5rem;border-bottom:1px solid var(--b1);vertical-align:top;color:var(--txt);}
.kx-tabla td:first-child{font-family:'JetBrains Mono',monospace;font-weight:700;color:var(--prim);white-space:nowrap;}
.kx-tabla tr:last-child td{border-bottom:none;}
.kx-tabla.sin-codigo td:first-child{font-family:inherit;color:var(--tinta);font-weight:700;white-space:normal;width:30%;}
.kx-scroll{overflow-x:auto;}
.kx-pasos6{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.7rem;}
.kx-pasos6 div{background:var(--f3);border:1px solid var(--b1);border-radius:14px;padding:.8rem;}
.kx-pasos6 b{display:block;font-size:.92rem;margin:.2rem 0;}
.kx-pasos6 span.t{color:var(--txt);font-size:.78rem;line-height:1.4;display:block;}
.kx-ficha{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));column-gap:2.4rem;}
.kx-ficha div{display:flex;justify-content:space-between;gap:1rem;border-bottom:1px solid var(--b1);padding:.5rem 0;font-size:.86rem;}
.kx-ficha span{color:var(--tenue);}.kx-ficha b{text-align:right;font-weight:600;}
.kx-grupo{margin:.6rem 0 .2rem;font-weight:700;font-size:.82rem;color:var(--prim);}
.kx-pastillas{display:flex;flex-wrap:wrap;gap:.4rem;}
.kx-pastillas span{background:#fff;border:1px solid var(--b2);border-radius:999px;padding:.2rem .7rem;font-size:.8rem;}
.kx-dos{display:grid;grid-template-columns:1.25fr 1fr;gap:1rem;}
@media (max-width:860px){.kx-dos{grid-template-columns:1fr;}}

/* v2: inicio */
.kx-orb .mascota{position:absolute;left:50%;top:0;transform:translateX(-50%);height:440px;-webkit-mask-image:radial-gradient(closest-side,#000 72%,transparent 100%);mask-image:radial-gradient(closest-side,#000 72%,transparent 100%);}
.kx-hero{grid-template-columns:1fr 1fr!important;min-height:420px;}
.kx-orb{position:relative;height:440px;}
.kx-orb .c1,.kx-orb .c2{position:absolute;border-radius:50%;}
.kx-orb .c1{right:0;top:0;width:400px;height:400px;background:radial-gradient(circle at 35% 30%,#fff 0,#E8DCFD 38%,#C9B6F8 72%,#A78BFA 100%);opacity:.9;}
.kx-orb .c2{display:none;border:1.5px solid rgba(167,139,250,.45);}
.kx-orb .bars{position:absolute;right:60px;bottom:40px;display:flex;align-items:flex-end;gap:12px;}
.kx-orb .bars i{display:block;width:34px;border-radius:10px 10px 4px 4px;background:linear-gradient(180deg,#fff,rgba(255,255,255,.35));}
.kx-flujo{display:flex;align-items:stretch;gap:.6rem;margin:1rem 0;}
.kx-flujo .kx-card{flex:1;margin:0;display:flex;gap:1rem;align-items:flex-start;}
.kx-flujo .flecha{align-self:center;color:var(--prim);font-size:1.4rem;font-weight:700;}
.kx-flujo .num{display:inline-block;background:var(--suave);color:var(--prim);border-radius:8px;padding:.05rem .5rem;font-family:'JetBrains Mono',monospace;font-size:.75rem;font-weight:700;}
.kx-flujo h4{margin:.3rem 0 .25rem;}
.kx-titulo-lineas{display:flex;align-items:center;gap:1.4rem;justify-content:center;margin:2.8rem 0 1rem;}
.kx-titulo-lineas h2{margin:0;padding:0;font-size:clamp(1.9rem,3.4vw,2.6rem);font-weight:800;letter-spacing:-.035em;line-height:1.15;color:var(--tinta);}
.kx-titulo-lineas i{flex:0 1 160px;height:2px;background:linear-gradient(90deg,transparent,var(--medio));}
.kx-titulo-lineas i:last-child{background:linear-gradient(270deg,transparent,var(--medio));}
.kx-cifra{display:flex;gap:.9rem;align-items:center;}
.kx-cifra b{font-size:1.8rem;}
.kx-nota-card{display:flex;gap:.9rem;align-items:flex-start;}
.kx-nota-card h4{margin:.1rem 0 .3rem;}
.kx-t-ok{background:#EEF9F2!important;border-color:#CDEBD6!important;}
.kx-t-av{background:#FFF7EA!important;border-color:#F5D9A8!important;}
.kx-t-ok .kx-icono{background:#DDF5E4;color:#17612F;}.kx-t-av .kx-icono{background:#FFF0D9;color:#8A5A0B;}
@media (max-width:860px){.kx-hero{grid-template-columns:1fr!important;}.kx-flujo{flex-direction:column;}.kx-flujo .flecha{display:none;}.kx-orb{height:auto}.kx-orb .mascota{position:static;transform:none;display:block;margin:0 auto;height:240px}}

/* pie: franja morada de cierre */
.kx-pie{margin:3rem 0 0;border-radius:26px;overflow:hidden;color:#fff;box-shadow:0 30px 60px -34px rgba(71,41,154,.75);}
.kx-pie-franja{position:relative;display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:2rem;align-items:start;padding:2.2rem 8rem 2.2rem 2.6rem;
  background:radial-gradient(520px 260px at 92% 10%,rgba(203,185,250,.35),transparent 65%),linear-gradient(120deg,#46289F 0%,#5935C5 55%,#7A5AE0 100%);}
.kx-pie .marca{display:flex;gap:1rem;align-items:center;}
.kx-pie .marca b{display:block;font-size:1.45rem;font-weight:800;letter-spacing:-.03em;}
.kx-pie .marca p{margin:.25rem 0 0;color:#E4DAFD;font-size:.9rem;line-height:1.5;max-width:20rem;}
.kx-pie-icono{width:64px;height:64px;border-radius:20px;background:rgba(255,255,255,.16);border:1.5px solid rgba(255,255,255,.35);display:grid;place-items:center;flex:none;}
.kx-pie-icono .kx-logo{height:32px;gap:4px;}
.kx-pie-icono .kx-logo i{width:9px;background:#fff!important;}
.kx-pie-icono .kx-logo i:nth-child(1){height:13px;opacity:.6;}.kx-pie-icono .kx-logo i:nth-child(2){height:22px;opacity:.8;}.kx-pie-icono .kx-logo i:nth-child(3){height:32px;}
.kx-pie .col{position:relative;z-index:1;}
.kx-pie .col h5{margin:0 0 .6rem;padding:0;color:#fff;font-size:.95rem;font-weight:700;letter-spacing:0;}
.kx-pie .col span{display:block;color:#E4DAFD;font-size:.86rem;line-height:1.45;margin:.3rem 0;}
.kx-pie-deco{position:absolute;right:1.6rem;bottom:0;display:flex;align-items:flex-end;gap:10px;opacity:.13;pointer-events:none;}
.kx-pie-deco i{display:block;width:30px;border-radius:10px 10px 0 0;background:#fff;}
.kx-pie-deco i:nth-child(1){height:44px}.kx-pie-deco i:nth-child(2){height:72px}.kx-pie-deco i:nth-child(3){height:104px}
.kx-pie-base{display:flex;justify-content:space-between;flex-wrap:wrap;gap:.5rem;padding:.8rem 2.6rem;background:#2E1A73;color:#CFC2F5;font-size:.8rem;}
@media (max-width:860px){.kx-pie-franja{grid-template-columns:1fr 1fr;padding:1.8rem 1.4rem;}.kx-pie .marca{grid-column:1/-1;}.kx-pie-base{padding:.8rem 1.4rem;}}
@media (max-width:520px){.kx-pie-franja{grid-template-columns:1fr;}}

/* adaptador de pantalla: una escala base (--u) y una tipografía de subtítulo que se ajustan al dispositivo */
:root{--u:1;--serif:'Merriweather',Georgia,'Times New Roman',serif;
--tit:clamp(1.7rem,1.1rem + 2.2vw,2.9rem);--marca:1.75rem;--caja:50px;}
.kx-h1-analizar,.kx-h1-pagina,.kx-titulo-lineas h2{font-family:var(--serif)!important;font-weight:700!important;letter-spacing:-.01em!important;
  line-height:1.3!important;color:#1F2A5C;font-size:var(--tit)!important;text-wrap:balance;}
.kx-h1-analizar,.kx-h1-pagina{padding:.1rem 0 .3rem;margin-bottom:.7rem!important;}
.kx-titulo-lineas{margin:3rem 0 1.4rem;}
.kx-marca-logo{font-size:var(--marca);height:calc(var(--caja) + 6px);}
.kx-logo-caja{width:var(--caja);height:var(--caja);}
/* móvil: una columna, escala compacta */
@media (max-width:640px){:root{--tit:1.45rem;--marca:1.3rem;--caja:40px;}
 .kx-h1-analizar,.kx-h1-pagina{margin-bottom:.5rem!important;}.kx-titulo-lineas{gap:.8rem;margin:2rem 0 1rem;}.kx-titulo-lineas i{flex-basis:30px;}}
/* tableta */
@media (min-width:641px) and (max-width:1024px){:root{--tit:2rem;--marca:1.55rem;--caja:46px;}
 .block-container{padding-left:1.4rem;padding-right:1.4rem;}}
/* portátil */
@media (min-width:1025px) and (max-width:1439px){:root{--tit:2.35rem;--marca:1.7rem;--caja:50px;}}
/* pantalla grande */
@media (min-width:1440px){:root{--tit:2.9rem;--marca:1.9rem;--caja:54px;}.block-container{padding-left:3.2rem;padding-right:3.2rem;}}

/* controles de Streamlit */
.stButton>button,.stDownloadButton>button{min-height:44px;border-radius:14px;font-weight:700;border:1.5px solid var(--b2);color:var(--tinta);background:#fff;}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--prim);color:var(--prim);background:#fff;}
.stButton>button[kind="primary"]{background:var(--prim);border-color:var(--prim);color:#fff;box-shadow:0 10px 22px -12px rgba(91,61,181,.8);}
.stButton>button[kind="primary"]:hover{background:var(--prim-h);border-color:var(--prim-h);color:#fff;}
.stButton>button:disabled{background:#CDBEF0;border-color:#CDBEF0;color:#4A4568;opacity:1;cursor:not-allowed;}
div[data-baseweb="input"],div[data-baseweb="base-input"]{border-radius:12px;}
div[data-baseweb="input"] input,div[data-baseweb="base-input"] input{min-height:44px;font-family:'JetBrains Mono',monospace;}
div[data-baseweb="tab-list"],[role="tablist"]{gap:.6rem;border-bottom:none;flex-wrap:wrap;}
div[data-baseweb="tab-highlight"],div[data-baseweb="tab-border"],.react-aria-SelectionIndicator{display:none!important;}
[data-testid="stTabs"] [role="tablist"]{box-shadow:none!important;border-bottom:none!important;margin-bottom:.6rem;padding-bottom:1.1rem;}
[role="tab"]{cursor:pointer;display:inline-flex;align-items:center;background:#fff;border:1.5px solid var(--b2);border-radius:999px;min-height:44px;padding:0 1.2rem;}
[role="tab"] p{font-weight:600;color:var(--tinta);}
[role="tab"][aria-selected="true"]{background:var(--prim);border-color:var(--prim);}
[role="tab"][aria-selected="true"] p,[role="tab"][aria-selected="true"] svg{color:#fff;}
[data-testid="stExpander"]{border:1.5px solid var(--b1);border-radius:18px;background:#fff;}
*:focus-visible{outline:3px solid var(--medio)!important;outline-offset:2px;}
@media (max-width:640px){
 .block-container{padding-left:.8rem;padding-right:.8rem;}
 .st-key-nav{padding:.2rem .4rem;}
 .st-key-nav .stButton>button{font-size:.7rem;padding:0;}
 .st-key-nav [data-testid="stColumn"]:first-child{flex:0 0 34px!important;min-width:34px!important;}
 .st-key-nav [data-testid="stColumn"]{flex:1 1 0!important;}
 .kx-logo-texto{display:none;}
 .kx-anillo{margin:0 auto;}
 }

/* ===== Kairox AI · adaptación móvil (≤ 640 px) =====
   Se agrega AL FINAL del CSS de app/estilos.py, después del bloque «controles de Streamlit».
   El escritorio y la tableta no cambian: todo está dentro de la media query.
   Las clases nuevas (kx-topbar) llevan una regla de escritorio que las oculta. */
.kx-topbar,.kx-solo-movil{display:none;}
[data-testid="stElementContainer"]:has(.kx-topbar){display:none;}   /* sin hueco ni separación en escritorio y tableta */
@media (max-width:640px){
:root{--tit:1.45rem;--marca:1.3rem;--caja:40px;}
html{-webkit-text-size-adjust:100%;}
.block-container{padding:.6rem .9rem 6.4rem!important;}   /* espacio para la barra inferior */

/* — navegación: logo arriba, pestañas abajo (alcance del pulgar) — */
[data-testid="stElementContainer"]:has(.kx-topbar){display:block;}
.kx-topbar{display:flex;align-items:center;justify-content:center;padding:.15rem 0 1rem;}
.kx-topbar .kx-marca-logo{height:auto;}
.st-key-nav{position:fixed!important;left:0;right:0;bottom:0;z-index:999;margin:0!important;border:0;border-top:1.5px solid var(--b1);
  border-radius:22px 22px 0 0;padding:.4rem .7rem calc(.4rem + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);
  box-shadow:0 -14px 30px -22px rgba(89,53,197,.55);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);}
.st-key-nav [data-testid="stHorizontalBlock"]{gap:.35rem;}
.st-key-nav [data-testid="stColumn"]:first-child{display:none!important;}           /* el logo pasa a .kx-topbar */
.st-key-nav [data-testid="stColumn"]{flex:1 1 0!important;min-width:0!important;}
.st-key-nav .stButton>button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:56px;
  border-radius:16px;border-bottom:0;font-size:.72rem;padding:.2rem 0;}
.st-key-nav .stButton>button p{font-size:.72rem;font-weight:700;margin:0;line-height:1.1;}
.st-key-nav [class*="st-key-nav_on_"] button{background:var(--suave);border-bottom-color:transparent;}
.st-key-nav .stButton>button::before{content:"";display:block;width:24px;height:24px;background:currentColor;
  -webkit-mask:var(--ic) center/contain no-repeat;mask:var(--ic) center/contain no-repeat;}
.st-key-nav [class*="_Inicio"]{--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 11 12 4l8 7v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z'/%3E%3C/svg%3E");}
.st-key-nav [class*="_Analizar"]{--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='m20 20-4-4'/%3E%3C/svg%3E");}
.st-key-nav [class*="_Modelo"]{--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3 3 8l9 5 9-5-9-5Z'/%3E%3Cpath d='m3 13 9 5 9-5'/%3E%3C/svg%3E");}

/* — tipografía y tarjetas — */
h1.kx-h1,.kx-h1{font-size:1.95rem;}                                 /* h1.kx-h1: gana a la regla de h1 de Streamlit */
.kx-lead{font-size:1rem;}
.kx-card,.block-container:has(.kx-pagina-analizar) .kx-card,.block-container:has(.kx-pagina-analizar) .kx-leer,
.block-container:has(.kx-pagina-modelo) .kx-card{padding:1.1rem 1.15rem;border-radius:18px;}
.kx-panel,.block-container:has(.kx-pagina-analizar) .kx-panel,.block-container:has(.kx-pagina-modelo) .kx-panel,
.block-container:has(.kx-pagina-modelo) .kx-meta{padding:1.1rem 1.15rem;border-radius:20px;}
.block-container:has(.kx-pagina-analizar) [data-testid="stVerticalBlock"],
.block-container:has(.kx-pagina-modelo) [data-testid="stVerticalBlock"]{gap:1rem;}
.kx-cab-panel{flex-direction:column;align-items:flex-start;gap:.2rem;margin-bottom:.8rem;}
input,textarea{font-size:16px!important;}                       /* evita el zoom automático de iOS */
div[data-baseweb="input"] input,div[data-baseweb="base-input"] input{min-height:48px;}
.stButton>button,.stDownloadButton>button{min-height:48px;}

/* — inicio — */
.kx-orb{height:auto;}
.kx-orb .mascota{height:190px!important;}
.kx-trio,.kx-cifras{gap:.7rem;margin:.8rem 0;}
.kx-feat{padding:1rem 1.05rem!important;}
.kx-flujo{gap:.35rem;}
.kx-flujo .kx-card{gap:.85rem;}
.kx-flujo .flecha{display:block!important;transform:rotate(90deg);align-self:center;font-size:1.1rem;line-height:1;margin:-.15rem 0;}
.kx-cifras{grid-template-columns:1fr 1fr;}
.kx-cifra{flex-direction:column;align-items:flex-start;gap:.35rem;padding:.9rem .95rem;}
.kx-cifra b{font-size:1.55rem;}
.kx-titulo-lineas{gap:.7rem;margin:2.2rem 0 .9rem;}
.kx-titulo-lineas i{flex:1 1 20px;}

/* — pie — */
.kx-pie{margin:2rem 0 .5rem;border-radius:22px;}
.kx-pie-franja{grid-template-columns:1fr!important;gap:1.1rem;padding:1.6rem 1.3rem!important;}
.kx-pie .col{border-top:1px solid rgba(255,255,255,.18);padding-top:.9rem;}
.kx-pie .marca{align-items:flex-start;}
.kx-pie-deco{display:none;}
.kx-pie-base{flex-direction:column;gap:.2rem;padding:.8rem 1.3rem!important;}

/* — analizar: pasos 1 · Datos / 2 · Resultado como control segmentado — */
.st-key-pasos [data-testid="stHorizontalBlock"]{flex-wrap:nowrap!important;gap:.5rem;}
.st-key-pasos [data-testid="stColumn"]{flex:1 1 0!important;min-width:0!important;}
.st-key-pasos [data-testid="stColumn"]:last-child{display:none;}                       /* columna vacía de relleno */
/* — analizar: método de carga (3 pestañas en una fila, ícono arriba y texto en dos líneas) — */
.block-container:has(.kx-pagina-analizar) [data-testid="stTabs"] [role="tablist"]{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.45rem;padding-bottom:.6rem;}
.block-container:has(.kx-pagina-analizar) [role="tab"]{flex-direction:column;justify-content:center;gap:.2rem;min-height:68px;padding:.45rem .25rem;border-radius:16px;text-align:center;}
.block-container:has(.kx-pagina-analizar) [role="tab"] p{font-size:.74rem;line-height:1.2;}
.block-container:has(.kx-pagina-analizar) [role="tab"] svg{width:20px;height:20px;}
/* — modelo: 3 pestañas en una fila — */
.block-container:has(.kx-pagina-modelo) [data-testid="stTabs"] [role="tablist"]{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.4rem;padding-bottom:.6rem;}
.block-container:has(.kx-pagina-modelo) [role="tab"]{justify-content:center;padding:0 .2rem;}
.block-container:has(.kx-pagina-modelo) [role="tab"] p{font-size:.85rem;}

/* — datos preliminares e indicadores: 2 columnas, etiqueta arriba y cifra abajo — */
.kx-grid{grid-template-columns:1fr 1fr;gap:.55rem;}
.kx-ind{padding:.6rem .7rem;border-radius:12px;}
.kx-ind .a{flex-direction:column;gap:.15rem;align-items:flex-start;}
.kx-ind em{font-size:.76rem;}
.kx-ind b{font-size:.95rem;}
.kx-ind small{display:none;}                                  /* la fórmula se ve en Modelo ▸ Variables */

/* — resultado — */
.kx-res{flex-direction:column;text-align:center;gap:1rem;}
.kx-res>div:last-child{min-width:0!important;}
.kx-anillo{width:148px;height:148px;margin:0 auto;}
.kx-anillo-i{width:116px;height:116px;}
.kx-puntaje{font-size:2.1rem;}
.kx-barra{margin:2.1rem 0 .3rem;}
.kx-fila{flex-direction:column;gap:.15rem;}
.block-container:has(.kx-pagina-analizar) .kx-fila{padding:.7rem 0;}
.kx-leer ul{padding-left:1rem;}

/* — modelo — */
.kx-kpis,.kx-kpis{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:.7rem;margin-bottom:1rem;}
.kx-kpi{padding:.95rem 1rem;border-radius:18px;}
.kx-kpi b{font-size:1.7rem;}
.kx-mat{font-size:.72rem;gap:.4rem;}
.kx-mat .c{padding:.8rem .3rem;}
.kx-mat .c b{font-size:1.25rem;}
.kx-mat .c small{font-size:.66rem;display:block;line-height:1.25;}
/* tabla de métricas por categoría → una tarjeta por categoría (cada <td> lleva data-label) */
.kx-tabla,.kx-tabla tbody,.kx-tabla tr,.kx-tabla td{display:block;width:auto;}
.kx-tabla tr:first-child{display:none;}
.kx-tabla tr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.3rem;background:var(--f3);border:1px solid var(--b1);border-radius:14px;padding:.75rem .8rem;margin:.55rem 0;}
.kx-tabla td,.kx-tabla.sin-codigo td:first-child{border:0!important;padding:0;width:auto;}
.kx-tabla td:first-child,.kx-tabla.sin-codigo td:first-child{grid-column:1/-1;margin-bottom:.2rem;}
.kx-tabla td:not(:first-child)::before{content:attr(data-label);display:block;font-size:.68rem;font-weight:500;color:var(--tenue);font-family:'Plus Jakarta Sans',sans-serif;}
/* variables: la descripción se abre como panel inferior al tocar el nombre (sin cursor en el celular) */
.kx-var .a .kx-tip-c{position:fixed;left:.9rem;right:.9rem;top:auto;bottom:88px;width:auto;max-width:none;z-index:1000;}
.kx-solo-movil{display:block;}
.kx-pasos6{grid-template-columns:1fr;gap:.55rem;}
.kx-pasos6 div{display:grid;grid-template-columns:34px 1fr;column-gap:.7rem;align-items:start;}
.kx-pasos6 .kx-paso-n{grid-row:1/3;}
.kx-ficha{grid-template-columns:1fr;}
/* ajustes validados en la app real (Streamlit 1.67): el ícono y el texto de cada pestaña viven dentro de un <p> */
[data-testid="stTabs"] [role="tab"]{min-width:0;overflow:hidden;}
.block-container:has(.kx-pagina-analizar) [role="tab"] p{display:flex;flex-direction:column;align-items:center;gap:.2rem;white-space:normal;margin:0;}
/* el ícono de ancla de los títulos desplaza la última línea del centrado; en pantalla táctil no se usa */
.block-container [data-testid="stHeaderActionElements"]{display:none;}
table.kx-tabla.sin-codigo{width:100%;}                    /* las tarjetas de categoría ocupan todo el ancho de su caja */
/* campos numéricos de Streamlit 1.67 (no usan data-baseweb): 48 px de alto, 16 px y controles de al menos 44 px */
[data-testid="stNumberInputContainer"]{min-height:48px;}
[data-testid="stNumberInputField"]{min-height:48px;font-size:16px!important;}
[data-testid="stNumberInputContainer"] button{min-width:44px;min-height:44px;}
.stButton>button:disabled,.st-key-pasos button,[data-testid="stFileUploader"] button{min-height:48px;}   /* el botón desactivado (envuelto en tooltip) y «Upload» quedaban en 40 px */
}
</style>
"""

_TRAZOS = {
    "objetivo": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
    "capas": '<path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 13 9 5 9-5"/>',
    "rayo": '<path d="M13 3 5 14h6l-1 7 8-11h-6l1-7Z"/>',
    "alerta": '<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16.5v.1"/>',
    "chispa": '<path d="m12 3 1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3Z"/>',
    "subir": '<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>',
    "lapiz": '<path d="m4 20 4-1 11-11-3-3L5 16l-1 4Z"/>',
    "base": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/>',
    "engranaje": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>',
    "barras": '<path d="M5 20v-6M12 20V6M19 20v-10"/>',
    "usuarios": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.5 3.2-5.5 6.5-5.5s5.9 2 6.5 5.5M16 4.5a3.5 3.5 0 0 1 0 7M18 14.8c2 .6 3.3 2.4 3.6 5.2"/>',
    "tendencia": '<path d="m3 17 6-6 4 4 8-8M15 7h6v6"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.5v.1"/>',
    "triangulo": '<path d="M12 3 2 20h20L12 3Z"/><path d="M12 10v4M12 17v.1"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
}


def icono(nombre):
    return f'<span class="kx-icono"><svg viewBox="0 0 24 24">{_TRAZOS[nombre]}</svg></span>'


LOGO_ICONO = '<div class="kx-logo"><i></i><i></i><i></i></div>'
LOGO = (f'<div class="kx-marca-logo"><span class="kx-logo-caja">{LOGO_ICONO}</span>'
        '<span class="kx-logo-texto">Kairox <em>AI</em></span></div>')
