"""Estilos e íconos de Kairox AI (tema lila, superficies claras y un único color de acción)."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--prim:#5B3DB5;--prim-h:#47299A;--medio:#8A64DB;--claro:#C2ADF0;--suave:#EDE6FB;--f3:#F8F5FE;
--b1:#E9E1F8;--b2:#CDBEF0;--tinta:#1B1340;--txt:#5A5578;--tenue:#6B6688;
--ok-f:#DDF3E1;--ok-t:#17612F;--rg-f:#FBE3E8;--rg-t:#8E1F3A;--rg-b:#A12A47;--av-f:#FFF6DC;--av-t:#5C4707;}
html,body,.stApp,[class*="css"]{font-family:'Plus Jakarta Sans',system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--tinta);}
.stApp{background:linear-gradient(180deg,#F1ECFB 0,#F8F5FE 340px,#FFFFFF 900px);}
[data-testid="stHeader"],[data-testid="stToolbar"],footer{display:none!important;}
.block-container{max-width:1180px;padding:.8rem 1.5rem 3rem;}
.kx-mono,.kx-num{font-family:'JetBrains Mono',ui-monospace,Consolas,monospace;}
h1,h2,h3,h4{color:var(--tinta);letter-spacing:-.02em;}
p{line-height:1.6;}

/* navegación */
.st-key-nav{background:rgba(255,255,255,.92);border:1.5px solid var(--b1);border-radius:20px;padding:.35rem .9rem;margin-bottom:1.6rem;}
.st-key-nav [data-testid="stHorizontalBlock"]{align-items:center;gap:.25rem;flex-wrap:nowrap;}
.st-key-nav [data-testid="stColumn"]{min-width:0;}
.kx-marca-logo{display:flex;align-items:center;gap:.55rem;font-weight:800;font-size:1.25rem;color:var(--tinta);letter-spacing:-.03em;}
.kx-logo{display:flex;align-items:flex-end;gap:3px;height:26px;}
.kx-logo i{display:block;width:7px;border-radius:3px;background:var(--prim);}
.kx-logo i:nth-child(1){height:11px;background:var(--claro);}.kx-logo i:nth-child(2){height:18px;background:var(--medio);}.kx-logo i:nth-child(3){height:26px;}
.st-key-nav .stButton>button{border:none;background:transparent;color:var(--tinta);font-weight:600;min-height:44px;border-radius:0;
  border-bottom:3px solid transparent;box-shadow:none;padding:0 .4rem;}
.st-key-nav .stButton>button:hover{color:var(--prim);background:transparent;}
.st-key-nav [class*="st-key-nav_on_"] button{color:var(--prim);border-bottom-color:var(--prim);font-weight:700;}

/* tarjetas y bloques */
.kx-card{background:#fff;border:1.5px solid var(--b1);border-radius:20px;padding:1.2rem 1.4rem;margin:.5rem 0;}
.kx-card h3,.kx-panel h3{font-size:1.1rem;font-weight:700;margin:0 0 .4rem;}
.kx-panel{background:var(--f3);border:1.5px solid var(--b1);border-radius:22px;padding:1.3rem 1.5rem;margin:.6rem 0;}
.kx-sub{color:var(--txt);font-size:.92rem;margin:.1rem 0 .8rem;}
.kx-nota{color:var(--tenue);font-size:.83rem;line-height:1.5;}
.kx-sobre{font-family:'JetBrains Mono',monospace;font-size:.72rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--prim);margin:0 0 .4rem;}
.kx-h1{font-size:clamp(2rem,4.6vw,3.3rem);font-weight:800;line-height:1.08;letter-spacing:-.035em;margin:.2rem 0 .8rem;}
.kx-h1 em{font-style:normal;color:var(--medio);}
.kx-h2{font-size:clamp(1.5rem,3vw,2.1rem);font-weight:800;letter-spacing:-.03em;margin:2.4rem 0 .3rem;}
.kx-lead{color:var(--txt);font-size:1.08rem;line-height:1.65;max-width:34rem;}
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
.kx-cifras{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:1rem;margin:1rem 0;}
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
.kx-mini-anillo{width:104px;height:104px;border-radius:50%;background:conic-gradient(var(--prim) 34%,var(--suave) 0);display:grid;place-items:center;flex:none;}
.kx-mini-anillo div{width:80px;height:80px;border-radius:50%;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;font-size:1.5rem;}
.kx-mini-anillo small{font-size:.58rem;color:var(--tenue);font-weight:500;}
.kx-lineas i{display:block;height:9px;border-radius:99px;background:var(--suave);margin:.5rem 0;width:150px;}
.kx-lineas i:nth-child(2){width:120px}.kx-lineas i:nth-child(3){width:90px}
.kx-pie-ilus{text-align:center;color:var(--tenue);font-size:.75rem;margin-top:.6rem;}

/* avisos */
.kx-aviso{background:var(--av-f);border:1px solid #F1DFA3;color:var(--av-t);border-radius:14px;padding:.6rem .9rem;margin:.35rem 0;font-size:.9rem;}
.kx-bloqueo{background:var(--rg-f);border:1px solid var(--rg-b);color:var(--rg-t);border-radius:14px;padding:.6rem .9rem;margin:.35rem 0;font-size:.9rem;font-weight:600;}
.kx-alcance{background:#fff;border:1.5px solid var(--b1);border-radius:16px;padding:.9rem 1.2rem;color:var(--txt);font-size:.9rem;line-height:1.55;margin-bottom:.4rem;}
.kx-alcance b{color:var(--tinta);}

/* pasos */
.kx-pasos{display:flex;gap:.6rem;flex-wrap:wrap;margin:.2rem 0 1rem;}
.kx-pasos span{display:inline-flex;align-items:center;gap:.5rem;background:var(--suave);color:var(--tinta);border-radius:999px;padding:.4rem 1rem .4rem .45rem;font-weight:600;font-size:.9rem;}
.kx-pasos b{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font-size:.8rem;color:var(--prim);background:#fff;}
.kx-pasos .on b{background:var(--prim);color:#fff;}

/* indicadores */
.kx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:.6rem;}
.kx-ind{background:#fff;border:1.5px solid var(--b1);border-radius:14px;padding:.55rem .75rem;}
.kx-ind .a{display:flex;justify-content:space-between;gap:.5rem;align-items:baseline;}
.kx-ind small{display:block;color:var(--tenue);font-size:.72rem;line-height:1.3;margin-top:.15rem;}
.kx-ind em{font-style:normal;font-weight:600;font-size:.82rem;line-height:1.25;}
.kx-ind b{font-size:.95rem;color:var(--tinta);}
.kx-cab-panel{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:.5rem;margin-bottom:.7rem;}
.kx-cab-panel h3{margin:0;}

/* resultado */
.kx-res{display:flex;flex-wrap:wrap;gap:1.4rem;align-items:center;}
.kx-anillo{width:164px;height:164px;border-radius:50%;display:grid;place-items:center;flex:none;background:conic-gradient(var(--c) var(--p),#E9E1F8 0);}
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
.kx-meta{background:var(--av-f);border:1px solid #F1DFA3;border-radius:20px;padding:1.2rem 1.5rem;margin:.6rem 0;color:var(--av-t);}
.kx-meta h3{color:var(--av-t);}
.kx-tag{display:inline-block;background:#fff;border:1px solid #F1DFA3;border-radius:8px;padding:.1rem .5rem;font-family:'JetBrains Mono',monospace;font-size:.68rem;font-weight:700;text-transform:uppercase;margin-left:.5rem;}
.kx-prog{position:relative;height:12px;border-radius:99px;background:#fff;border:1px solid #F1DFA3;margin:1rem 0 .3rem;}
.kx-prog i{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:var(--prim);}
.kx-prog u{position:absolute;top:-6px;bottom:-6px;width:2px;background:var(--tinta);}
.kx-mat{display:grid;grid-template-columns:auto 1fr 1fr;gap:.5rem;align-items:center;font-size:.8rem;color:var(--txt);}
.kx-mat .c{border-radius:14px;padding:.9rem .5rem;text-align:center;}
.kx-mat .c b{display:block;font-size:1.5rem;font-weight:800;}
.kx-mat .c small{font-size:.74rem;}
.kx-c-ok{background:#E5DAF8;color:var(--tinta);}.kx-c-mal{background:var(--rg-f);color:var(--rg-t);}.kx-c-det{background:var(--prim);color:#fff;}
.kx-tabla{width:100%;border-collapse:collapse;font-size:.88rem;}
.kx-tabla th{text-align:left;color:var(--tenue);font-weight:500;padding:.45rem .5rem;border-bottom:1.5px solid var(--b1);}
.kx-tabla td{padding:.6rem .5rem;border-bottom:1px solid var(--b1);vertical-align:top;color:var(--txt);}
.kx-tabla td:first-child{font-family:'JetBrains Mono',monospace;font-weight:700;color:var(--prim);white-space:nowrap;}
.kx-tabla tr:last-child td{border-bottom:none;}
.kx-tabla.sin-codigo td:first-child{font-family:inherit;color:var(--tinta);font-weight:700;white-space:normal;width:30%;}
.kx-est{display:inline-block;border-radius:999px;padding:.1rem .65rem;font-size:.74rem;font-weight:700;white-space:nowrap;}
.kx-e-ok{background:var(--ok-f);color:var(--ok-t);}.kx-e-par{background:var(--av-f);color:var(--av-t);}
.kx-e-no{background:var(--rg-f);color:var(--rg-t);}.kx-e-ne{background:var(--suave);color:var(--prim);}
.kx-scroll{overflow-x:auto;}
.kx-pasos6{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.7rem;}
.kx-pasos6 div{background:var(--f3);border:1px solid var(--b1);border-radius:14px;padding:.8rem;}
.kx-pasos6 b{display:block;font-size:.92rem;margin:.2rem 0;}
.kx-pasos6 span.t{color:var(--txt);font-size:.78rem;line-height:1.4;display:block;}
.kx-ficha{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));column-gap:2rem;}
.kx-ficha div{display:flex;justify-content:space-between;gap:1rem;border-bottom:1px solid var(--b1);padding:.5rem 0;font-size:.86rem;}
.kx-ficha span{color:var(--tenue);}.kx-ficha b{text-align:right;font-weight:600;}
.kx-grupo{margin:.6rem 0 .2rem;font-weight:700;font-size:.82rem;color:var(--prim);}
.kx-pastillas{display:flex;flex-wrap:wrap;gap:.4rem;}
.kx-pastillas span{background:#fff;border:1px solid var(--b2);border-radius:999px;padding:.2rem .7rem;font-size:.8rem;}
.kx-dos{display:grid;grid-template-columns:1.25fr 1fr;gap:1rem;}
@media (max-width:860px){.kx-dos{grid-template-columns:1fr;}}

/* pie */
.kx-pie{background:var(--tinta);color:#C9C2E6;border-radius:24px;padding:1.6rem 1.8rem;margin-top:2.5rem;display:flex;justify-content:space-between;gap:1.5rem;flex-wrap:wrap;font-size:.85rem;}
.kx-pie .kx-marca-logo{color:#fff;margin-bottom:.5rem;}
.kx-pie a{color:#E3D9FA;}
.kx-pie small{display:block;margin-top:.4rem;color:#A79FCB;}

/* controles de Streamlit */
.stButton>button,.stDownloadButton>button{min-height:44px;border-radius:14px;font-weight:700;border:1.5px solid var(--b2);color:var(--tinta);background:#fff;}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--prim);color:var(--prim);background:#fff;}
.stButton>button[kind="primary"]{background:var(--prim);border-color:var(--prim);color:#fff;box-shadow:0 10px 22px -12px rgba(91,61,181,.8);}
.stButton>button[kind="primary"]:hover{background:var(--prim-h);border-color:var(--prim-h);color:#fff;}
.stButton>button:disabled{background:#CDBEF0;border-color:#CDBEF0;color:#4A4568;opacity:1;cursor:not-allowed;}
.st-key-banda{background:linear-gradient(120deg,var(--prim),var(--prim-h));border-radius:24px;padding:1.6rem 2rem;margin-top:2rem;}
.st-key-banda h3,.st-key-banda p{color:#fff;margin:0;}
.st-key-banda p{opacity:.85;font-size:.95rem;}
.st-key-banda [data-testid="stHorizontalBlock"]{align-items:center;}
.st-key-banda .stButton>button{background:#fff;border-color:#fff;}
.st-key-banda .stButton p{color:var(--prim);opacity:1;font-weight:700;}
div[data-baseweb="input"],div[data-baseweb="base-input"]{border-radius:12px;}
div[data-baseweb="input"] input,div[data-baseweb="base-input"] input{min-height:44px;font-family:'JetBrains Mono',monospace;}
div[data-baseweb="tab-list"],[role="tablist"]{gap:.6rem;border-bottom:none;flex-wrap:wrap;}
div[data-baseweb="tab-highlight"],div[data-baseweb="tab-border"],.react-aria-SelectionIndicator{display:none!important;}
[data-testid="stTabs"] [role="tablist"]{box-shadow:none!important;border-bottom:none!important;margin-bottom:.6rem;}
[role="tab"]{cursor:pointer;display:inline-flex;align-items:center;background:#fff;border:1.5px solid var(--b2);border-radius:999px;min-height:44px;padding:0 1.2rem;}
[role="tab"] p{font-weight:600;color:var(--tinta);}
[role="tab"][aria-selected="true"]{background:var(--prim);border-color:var(--prim);}
[role="tab"][aria-selected="true"] p,[role="tab"][aria-selected="true"] svg{color:#fff;}
[data-testid="stExpander"]{border:1.5px solid var(--b1);border-radius:18px;background:#fff;}
*:focus-visible{outline:3px solid var(--medio)!important;outline-offset:2px;}
@media (max-width:640px){
 .block-container{padding-left:.8rem;padding-right:.8rem;}
 .st-key-nav{padding:.2rem .4rem;}
 .st-key-nav .stButton>button{font-size:.78rem;padding:0 .15rem;}
 .kx-marca-logo span{display:none;}
 .kx-anillo{margin:0 auto;}
 .st-key-banda{padding:1.2rem;}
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
    "check": '<path d="m5 12 5 5 9-10"/>',
}


def icono(nombre):
    return f'<span class="kx-icono"><svg viewBox="0 0 24 24">{_TRAZOS[nombre]}</svg></span>'


LOGO = '<div class="kx-marca-logo"><div class="kx-logo"><i></i><i></i><i></i></div><span>Kairox AI</span></div>'
