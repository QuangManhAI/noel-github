"""Giao diện riêng cho Hoài Trân: hoàng hôn tím, hạt sáng bạc hà và vàng, dấu chân mèo thay trái tim.
tao-qua.py áp các thay đổi này lên mau.html; trang của Mỹ Uyên không dùng tới."""

MAU = {   # màu cũ trong mau.html: màu mới
    # nền trang, nút, thư
    "#050b1f": "#1a0b2e", "#071230": "#241040", "#16295a": "#4f2a80", "#b3122f": "#6d2e94", "#451224": "#33164a",
    "#e9657a80": "#9b6fe080", "#ffd9b8": "#ffe0b0",
    # bầu trời
    "#040919": "#150827", "#0a1a44": "#371663", "#17366f": "#7c3a8c", "#3a639c": "#f0a184",
    "rgba(120,150,235,.05)": "rgba(170,120,235,.05)", "rgba(205,150,220,.045)": "rgba(110,225,205,.04)",
    "rgba(80,110,200,0)": "rgba(130,80,200,0)", "rgba(200,220,255,.34)": "rgba(255,220,170,.36)",
    "rgba(150,185,255,0)": "rgba(255,190,150,0)", "#fdf6e3": "#ffe9b8", "#e3dcd0": "#f0cf98",
    # núi, thông, tuyết
    "#6f93c4": "#b58ac8", "#34588f": "#6f4696", "#234577": "#5c3580", "#7899cb": "#c6a4dc", "#2a4a80": "#5f3c8c",
    "#12294f": "#2e1650", "#6585ba": "#a583c8", "#12244d": "#2c1650",
    # hộp quà
    "#c21c3a": "#1fa392", "#930d28": "#12766c", "#780920": "#0c5a54", "#d92b49": "#33bba7", "#a9142f": "#178678",
    # hạt sáng, quả châu, câu nhỏ bay
    "#ff8d9f": "#6fe8cd", "#ff2946": "#a45cff", "#8fb8ff": "#c9a4ff",
    "#d3213f": "#8a4fd6", "#7d0a22": "#4d2391", "#f2a9b2": "#7fe3cd", "#b96873": "#3f9f8d",
    "#ffb3c4": "#9ff0dc", "#ff9fb4": "#d5b5ff", "#cfe0ff": "#ffc9a3",
    # pháo hoa
    "vec3(1.,.35,.42)": "vec3(.35,1.,.8)", "vec3(1.,.72,.8)": "vec3(.75,.5,1.)",
}

CHAN_MEO = r"""  heart(){const T=textPts([TEN],1.9);S={w:2.5,h:3.5,op:0,pit:0,sway:.35,beat:1,fw:1};   // dấu chân mèo, tên ở dưới
    const PEACH=hex('#ff9e6b'),toes=[[-.8,.42,.2,.29,.35],[-.3,.86,.215,.32,.1],[.3,.86,.215,.32,-.1],[.8,.42,.2,.29,-.35]],pad=[[0,.12,.4],[-.32,-.17,.31],[.32,-.17,.31],[0,-.12,.36]];
    const depth=(x,y)=>Math.max(...pad.map(([a,b,r])=>1-Math.hypot(x-a,y-b)/r));   // 0 ở mép, 1 ở giữa
    for(let i=0;i<N;i++){if(i%9==0){dust(i,1.8);continue}
      if(i%9<3){const[x,y]=T.at();put(i,x,y-1.08,.08+(R()-.5)*.05,R()<.6?CREAM:GOLD,.3,.006+R()*.006);continue}
      let x,y,d;
      if(i%9<6){do{x=(R()-.5)*1.3;y=-.5+R()*1.05;d=depth(x,y)}while(d<0||R()>1.15-d)}
      else{const[a,b,rx,ry,t]=toes[i%4],r=Math.pow(R(),.38),v=R()*TAU,u=Math.cos(v)*r*rx,w=Math.sin(v)*r*ry;d=1-r;x=a+u*Math.cos(t)-w*Math.sin(t);y=b+u*Math.sin(t)+w*Math.cos(t)}
      const z=Math.sqrt(1-(1-d)**2)*.2*(R()<.5?-1:1);
      put(i,x,y+.12,z,d<.13?(R()<.7?ROSE:CREAM):R()<.7?PEACH:GOLD,d<.13?.5:.3,.007+R()*R()*.014)}}
"""

MO_TA = ("rồi trái tim giữa pháo hoa", "rồi dấu chân mèo giữa pháo hoa"), ("Nền trời sao đêm xanh thẫm", "Nền trời hoàng hôn tím")


def ap_dung(h):
    def doi(cu, moi):
        nonlocal h
        if cu not in h: raise SystemExit(f"giao_dien_hoaitran.py: không còn thấy {cu!r} trong mau.html")
        h = h.replace(cu, moi)
    for cu, moi in (*MAU.items(), *MO_TA): doi(cu, moi)
    dau = h.index("  heart(){"); cuoi = h.index("\n};\nlet stage=", dau)
    return h[:dau] + CHAN_MEO.rstrip("\n") + h[cuoi:]
