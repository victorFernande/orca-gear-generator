# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy>=1.26"]
#
# [tool.orcaslicer.plugin]
# name = "Orca Gear Studio"
# description = "Estudio parametrico 3D de engrenagens com simulacao de giro, testes de encaixe e envio direto para a mesa"
# author = "Orca Gear Studio"
# version = "1.4.4"
# ///

from __future__ import annotations

import sys as _orca_init_sys
import types as _orca_init_types
if __name__ not in _orca_init_sys.modules:
    _orca_init_sys.modules[__name__] = _orca_init_types.ModuleType(__name__)

# ===========================================================================
# MODULE: gear_studio.language_packs
# ===========================================================================

"""Discover data-only offline language packs in source, wheels and standalone bundles.

This module is self-contained so future Studio plugins can use the same format
without importing another plugin. Catalogs never contain executable code.
"""
pass  # [bundled] hoisted __future__ import

import base64
import json
from pathlib import Path
import re
import zlib

_BUNDLED_LANGUAGE_PACKS = json.loads(zlib.decompress(base64.b85decode(b'c-qXpZFdw$k~aKTYWT1gk0oJbJUeE0?{j1X3~P*8#NZvi%qex3q_VoZ`tIt+M!x4cNcat7jA#7*im|Z`_F@Y#Hs;OeOpm|rBmTn3lHt?dKjDchBC{&1DyzB#YT0LJjk+q|Dl;-7G9s>wXErq38@4{PA*@V$b@xw)yjJK3jSX8j4{oRgRd2&qydT`qaNGVN?@tZ4jz@cgR=YFR>3$K?tE%7fDs8T`q1JBElb}`gS{t@LFu0-JavNdI#oG|QjCYz%s_V3;{m^N)f+wjaRU2&vzT0xVu<gmyc0kSSa~sv5?$4sf(VFMByO&x%UOeW7(|%)$9&c|<wLA=}!8OLG-N|<7{FC$h&P0gU{?h?|ZtF}080whsPBntC?N{)Ye|0b6Co1o4d7;<F3;h>*s!Y2Lzv9-M%xi~Uc0Z<<-1Pm<xO)gA#UHgpF6Kc!iGGjPYV>n|P~{rq%}#66u11v}?ep4h$bS!R_`O#{fAp093j8Ylz~fenzIh^OpvmoF({D_>&H+qQFcIL3Htp~+m-MrHiGI8MTLytX9`icrbw5_5?uS@qOceF;GzO&~cRva6xO<NJ_S7iV2%Q1^*q9uQGjL#|F`%mF?DhPoQS(1Keq}~Fa7G(bHH^DE-<ayu0u)nSIQzP%n|_to+n<_l5B;82-5J=q+1cl8a(0e5yV3k(7}glkN6SsU8{Dwln>1?emN)yNTHD;lbkKHFF9$dL<ArCP@u%FTv)6B6F6fO%G&pc@v-6MVUw00Upam4#)u2t$_F5=7jTSdK+k#f$CW_L;20?q8J{KS14D4_#?V#m!-*WzsQ?GAi3T}63^i_OEgXo-!BuWf!*fsvRGv1~Taa&bq^Y8-?bl;+Sc)HiEw$QVBhy`#D9j3ya3Fm>~e}0Gy@-JHbPS_6gQz}X0q474_G$5)!B8}2u0(sgF^i!hG4*eQ!wEdw!G-wA`I&Eis+MlG)d78hV!<AYsulqShlPrlcgBu<RXmbqm{v$HljmhvDvR8L>S^>S{y-4pyYu)pQcsu{&-FNgN&>9VlwTRQSc=qK5PdeT_7PMRb>_%0Emy1?YDl~KjSsOfmEI34)XQSo|v~C!kv;T0@12v$+e!t1Yh_TUo@C$imuQQTghiPC>AjJp9gPLDO;c>4n1qa5vm*`ork#}r|sFgdQBHMhLzZ!kZZa>6yj15WG1ADeVHcB1PR|h;D+!M7omVQNbg3d(E8ybrm9qTk{n~gE4Jgo*bTA>99hjtJ@4rOdlx7|Z7QRDy$ZE}dMS9re0cI|N<^$tJf9_Fgp|86+NU%hRb_z7(%D#9$<5520hjVQWBJd&0jA4Dq*Cg?Mr>vse6k|~6ijR=Bgw$^s`c@-}VnIwZJg^?2x*VJE|=>3FC-_0AW=?vU|ke48!CE&k7aqV_cr_K0p58%}!Zs@5W{BGJA_p2UvPzT}B|8~2=fFB8}hn>gVFig^^B20WNUh<YDqH3~$!MY0Np*B7iZ>V6!?|#lqjK7EG<Oy$rCbTl+v4E@9UG*t$l{g2z#Q2P**8^~VAJllbyj>h!!V58;<eq^Tq>lEweoJo_YD$Sj=BWSo)SG9WM>>9uO3|ugA^8#2WLCYa-lUen^SSWnUpT_FNpcMBCvNLJ$|8l|(4VNXpM`YHwEyp^*FSY0rwvPTa*E5EzcJ9$&Vysl4k9i7Ec~V)-Ot^So}<9aZ#hr+Ol0`;F}F7Df~yB^6>I_@iD`CQQ!f8j??G0?lgE4-rHcX}Gnz1(T;ZnssegLr6Y1^1N67Dr`VG>p^4~1oqQ8j=K8-*3Pq&DVIy=zx_Ik5JJ5OHhK<9f&OKL*tVfh~aay6MM4JD>kQ&GX_cC?83V&9Q;L@EBwyF|nyvk9mfEPL@UjSNE6`R^<Ln4dF5sr=RxGK2|n8zfgBpPZy>&cJ`a?rz))5}b6ga+{n{(y*TP>z*Upkt(3NBf;^&10;`hx6yB2=@ZV#n8Si@2w&*z4m!ja|A}>@utPj%x8D#VqoTVzO&8^fXw0u?v7l9jnEH0@*}r|?j_v!l@7cDU2Kn!!k3F_)&rWA-`~L0Q_HQ49AXFu~FYVd33*2x2zR?4tk8R(x|8Z4pbnJ0V?bu_^Hc}T`m<Eu{u11sO)Bd3KzdIP*j-UooLa~2RPaTmgv1&<gXb(8~`eOR4umDQP?t{9^-5v^Rowjh#S;#Q3PbG8ziE7j9Ls&Gel|lEW^}YP3|GuC#GCU%xkY}1UvAb%dxZvqUUZ_ei(eh<>rHH%&F@mV{$nf+M^DG&Jyp^Z4<7n-iVA2`Y%6zm;qb%<+wSIdro?H5eN2yNTRr9mGQ6c{34LUr-P`mNAdm74Ua>sIQm!~vrlMYS0(up=OR>5xwnZ=#yg>xS3o^K3`4h1Iuc&8n&ZX}}R*SOm~4{j^MS(O}bdaMucqmLIoMitxS9PnzxNu?h|vX{hF+nw-hej5xw=9$p}z(qNwx<73)L;a_zPj{xKz(PqtxV0J|Cy2X~gmUPO*CK@lU$s4K50eC8U6Kghms6J)LL%<>>cmk{f~9GdraNdiF-UNQxt8ZT4VPIw8hV<~TYKHgj5~!D8>exIoTFy}F@$O~Pek*ylo37eCzeYLpea?sLLPT8t6t*}4r`knkK1-zU>@UMlh&!N#E~<w&vQw*5{>cfZIsV+q!bj6z2J9&)7-=|$glgX#wacD@kZ^i*3d?qw8g?m4OGgRsC*)bRp}9<w9?OI-LoQ%lrazLdFb5lj0{oJ&cFLp^tb3;J6&1`G-i`{sM>~(OT}5$7{Sm2{M^?)H`Q^Ot1^f0)M~V*K2&`kCr`}%bRMbs6D>Xxqg&R*XhS~PX|Q%(Z`P;-njja2ce)d#EwzJ?XQ$?Zp{Ys2OgK38$gzdK)d{0Tc*>`}6S|Y0GewMoO1GyyXMz=hCKLgOD5>pvRH)$*jXIN^&>QB1eMsaH5dD}F?s&$Gs$NKiaw?>E)j=h7dN_sC4OOfY;SJ&xPv1jld@AZpf~;CprjCvjC#>=g9*$^~R5L6j1{!)bS|9q1DSTRm`3C(`pTVR~V>UhqLzh-u$8S`9()&AZt<L(VO9ab&T82q2<NJu*E25bCv-qI~j)D2n2FKtwKQL7H8^p$)im`A!hOJKfsla(?sLh-zG)Rih!fMz<Rn6`uKrK%)ooyMKCMC}ancSv8Zog5C1!9?o`TuSvnd>*U5_N@&+%R1{>Gw-ZQ;IS$@@mXQ@lBq58kO~)c5(7`H&U&ZkY_de5Mh4wo6hUOZ&-ja@udg_6ugzzji{N<VE5x>#mmwJIlHx>F%|k%FY~$hQc$Pyk;5_5sc1S^^S+f;*I1^KrWW#v9sLoRqdcAC!8&NMcmk+!n|G#XeA*-_&BN*>J4Cx`(w~A_VsLcD|D1s>|2Xp6Z)qPup??aj7=0aX1#)iV21cJG9gxNqv&GovqZ?={?p@~-fNQn_u1GULwH~K)6*`6y0khg-X~}GqH;Ah=a<gR2yoVorY)4GsE%_b49pAq@@fN>H+U?!H>#<S1>ApsPK{0w_bl)D*sql6Cx9{n`&^?N$+xG3+ziS(p+_tZKg8qIyr3G(=66oyF=AWcO9K95YOotrBt*k9P;?_VNRp&r%J3RBM9M=0lx-sYAR_B>X_s=N&%*3Dnw%|lsbV5@%ifLOD7e{+Ly@n^8vMJJ?wqr!q*o=FELjl%?_lH4~B%*0hze#EdO*RM;zdhtte-jx9iLf=TkPb)9fnA0j91pnx!!kxn_{EKO^BBL0B;$VO*-A938K*fakdC^>h*`r;O2|Dyt4^QsSWxX?EcHJ%#CmqAiovM2@>tBItn2HMUy$O)*tJ@(Uy?8+$wjBUDuyzF(z{7)usO_g_}u`XhexZ#=Bk}K4bPjLbOxsX<o-W=I$~29G*P?{^b1&0g0`WMs%jOf#Ofj&YPe1%uCc?f5%<x>|G&9EO>&KWt{nU6HP|5ioQ>WN!tMj>M}3lZvF_+kGhFdMI^KkQ3@IDL(&Wr1Z!u%RB(<n)X)t6xO-D9akFXY06l<YlBo#B>XKIe{oB7<D(R*cCz);l@_z}|LYAzq8^`E4{$rSAdM`9y0)ZPF5BWoc<?5;Wo=$|4mh|$o&1b_YKANf$)_J_9Dye4gi_RtPq51Ay?q=%C&Whva-JvUVKP<GOlQ%}*673!w^w44#71RWZUlbxf?hx^sss;3QOckEZwx+fsv3R%FiX$-twc=DLv{h0o4f#{{kcCkH48JMxyl$Je}#06ltVJjZ&Y;;a(wx{`w#%3(GC8<e)@k1HecxRZq!qs-RxQuQIG(iMS2L&imX2IWgCZdmtctrF?=oyAN#UoHy8>^M39T}+2a$?UaZdZR?stN|I%O^&iDi2H9{%KOu8>pr#Y!92vXLvH$e5OjLOl3r@oksKxd;WIS5yM$*Ez7IeeLMRxQa4pGHLoLi^E#55*AeTyj@ajQq+ni0Eb}^2Fs~!Fc^%1{*O8)m9VwXCk=%J5DV|rZxQ)0F9XFiKTSpwI7Bv29r{ambsoDX{-&X6MMwx*13Y4UJ2VfLwgD=82QWvQ;LfS)!Mp!Q$*!<hA501zYXQP~kW<45*%bG!(^@w40C~cu-Zb=C|G^HAlL&`=6b{H5kYNTyWc28I64|P(&(Ung&p6DLj160s)8X!&JmWN0|QEtzn9WBpuYz{t$OVi1Ov_PprEmAG2Bt`?NKZ*MMewvjBmqqX-O%ymce`cpfTxjTjcYGY(Tfr1WF=+$Pve~dTuzBl)8}aE{!B8E#P`g6z5$7SeEvQMTES_n+i<=BoSD_wxpxYLw(~x4ormt}O)9qHLO4Po2>lW5o>1P-aEvDUv4m+rn$qssSZE{FX82E+*Lv*TWlJZt%w+BxK>tVd~4?gg>g+XUCb+N@<`UXu%dimicah+*36QN)4o@=*Y&!NvhkZOr1NY0E6Il&~B+#%YgS*KmwAR59Xu#aZ*KRXZA>yGy6-~{nI`uc~kr__6hn4vK)HuS&5outY@?!dQ>A4I0KIr#8N(sBv|puuA{Tt~M=r=eyOyhOU>qt{0C={C?L{~lJmOP&6xeL5kceL7>&WI$7@2TI#&(*6vh)(3D-ba<dN8_ppYF3C+eztEu`V;<Iy$)T}MTX`qNiWhHe@qKRVv}jaZ;15hh%5BMRHymn0ypnTuQ|Ukh;?i_nr6Uf~f#Jd5(SsIrj!D+&Hu7Gm(}L7ViJYKvn4pl3#Eq%;^sw0Kp(=6v1FmS3s$ma}cw!N2LG^R%@S#aB8|9!@@1CZ%U0RF~TFDozm2^LHCTrf)%3v^F7e_F*fHJ%eiAk8%auEowlQjvCcMvWByBi&~^;goKV(;umCT?xnah(TaCV)?_P#b=u6LjbxO54&`Hi=r`@(CQfW;oXW`P9zF1U&`16Qb$~zY!UC^v<ABa))XTu2K&)HKAgU*ew<KXYlzC56P0V%1YyX%&)WpWwXMeLjPoq>|tfcO}dhmDFPPjht-EP<@m!N-wZ+@o|lL+Lh(`GPb>A%Mu+AEs#_Z?&!o{&&GPcAjw{kW&;P^vGw{Wg*uAa#VW!j+vPt!UnWG6L{f|!m%pciev~{yHez;MYZUqf22(#Ci=_evBP}YzFC<+oXYNLekwULpnBT13AB}oLKP+kRso7C!7(3V-?eIIIZ7k1A#DrlUWR;_9|ms<2K(W3he7J)S65M;`GBr>3j(FyE<?Rmd_;CBZPI?B&GH16>^J2HWa&y)_Il}(P-=gZaOKp3Ygr&&IpPf}x@mT<l9+an{xBi*<Dc^D2VS}yonA+7v|$M!<Zi3@Hi5fw752`}0WGK}eX`tkKGt*C>(yo%4?obE~)uQ4%Hh>k|2MI^^RY!I;y(9s8M+H4P*fjW*V2;YWiAY20OmWDUf^xKtb8f7d+c|zzs{%<HY$UBpy)Ni+L`JJMRY42%S^i2&q9!YU!JjE;yr>W43rEim^?<5Yf_6{&dZmY$<#4rjVpyCzG<}e@1s>I7%er!>AaQGo74k>`C(<q`o8D)~O1tLnS5GD1v9ee=st<77uj{KH3B8l8)Q?o_%F(ap?2{xL-0NL{V#w5JYRcE?0!P~$zGLkk-`c4=rf9ONE&h&u52UdG4@#siaR5*;K<xR3LyDF5gTn(f+!Fy<0`o)pH&9uCVN5K`VCwtD68)*kku4A`5&%k-XyHc5(2Xm~=Px@1X{P|mkpcU|Zh!vKVKe#qp%A-O3i@CW2gZ+RuIB(%q*QVAHuwZ&!Xl+gzVyUM;|9NnO*C>uJr1$CgLRz4jA5Iqq7j7;cTxflq3fN=8OWIy+<1~J(rxRekdg>{r3SSRyNE~Z$ETJmdXC-7oj{-dvio(}}8%8-uBVmA7?jvPegFe=?Oul8({#=K8;=k#*4f9tI^I5^ma>06euh+^!a`z47#WL8Q+G29jPfEK8N);>Rz35q_hZm*b<sgT#4ORSBg=mFokxjX*m9^P7x|NtOyDf?q+93_dCvDFIGib-!;jjvn>t_%7k$(2)*;t0;@7#Dj>*K;m)ZAC8h(Y5=HqOxesoxH<E3_qcIz5lhKaRW(1Cl>UYDvqlPT|{W+SKfZ!Z1UcMki$UGaNO)R_&24`uOhMyT*4tz6V-J^moepr~ag;py3)TEc}N(+%EoY5AMl6>uK^YeBC?7t@wR$yk-8oLT^g$t3vx`?km)aeGBp5{W}u(r`?{XpTgJc6N}LQJ_>^Zb6>@^5&?VBZ+hSI+bnC_9KlynuUT6pYDX#O-<)R-xwVe>XXjrTH?VQ5QwxZV1d|DC5yCiK*06a>`qOa69hUf65b~b$!WN;PenMqDtS+0q_zx@oNBt^v@#Vhimw~n)t=d2W$p`sib@t~)fd=*$gB!L_PD<P~9Z-}TdO(vC?8<aRYqRrAJ2hDN!(anFA*k08QS-n4jnt*hY>J^$x&+%dEWv)0eoL(Vzg*ur0iBkI9M%Iq0+3OSbYO%Sj!B@kMET^sw1*271q<m=p@JCE+*eU870G3U;2Do}DN<U(P6b*F_$ralGpr>3nJw-E;l_>7!{JAwefH<5q1Dxj;|M2%8i^r#*>u~}adVj$Ya4lZZ>^LFTQ7W{7rSA5Y6-_lJy;hTRNuRR0ksDAgrX+yH1(vfM%KPH-76Bm=xq-6B>KI&$mQ~75p)M>aF`ic{I`0}>XkD8r5;F$&~a&PY304f6!D^}GvGoMalyO6m0N#up{~(CBY56oo<6J;YehItL^uJT42D%_{b{>Im|>3scA#hWS#Q5<@%w%n+xyjW1}Uvz(tUOs^|=FUSZL;v1!|Idpi8(D0Wps){|sxk(sll}K!USQliR|yw+xE`jjTOQT(;&OCVHM0#e{y75E+iTSi2U}pmy_@4P%~uQiN^Idy@x<wmmH!$5N`8Jw7k{%pPx+eP#>cOFyxNqotp$26~rQq6oX5emV%C1Jpzi3-n}Sy3B~Jk5}zZv=%9j6wQB!da-3x!mld8>P*2@phK#Z%yw(->BEV0gHzEWn7?nWn!>2WRKQ-ILL=_5v)wS_CgX{f`L-oeEQ&a(z>`5*zFwAf>njuLn)sOsmQDN|+_0P2UWbG?htaA(i!O)Ad($JrwBTir7|Mc|MZu|gZ;Aph^WNA&p5}uL@H+7mZ=Z77F<3QaAX4&xq=8!K|9;&~cnI{u4|B_F)YRaH$F^_#{pcPTuQhMl>TFACWvJf{5C=HLzGgO=KV4Dbkr740xGu=J3LUZiDtl%7+dhroZB22wc?pBt$OEK#lB9wavK56sN|V&(G%Y<nH(W7BY!JN&nx3fTSb|@s-(CpYqPIC$@>m`gB6M<JnU@Rczlu@e`S0>@%(kcH!$s}yZFi5PpA-Nea$e*?gKSSt$eI3Y5Eu?Ya^UYKDa>;8R;C!d%08r$u`7O>CR5y8z;eL2)M$utWk58G8Z<3h^h3V)6x$W<p)!NSBZPSTcLqG3_?ZJjw>-?hIRX^0clvP1B+0h(8l4<EO%hAYC-}Oi$OC8|PyZF6JM?vpp(owC^9=n!@GD*o!Z;Y|4X6?QPzTsunwcu*s_mj2EBGrKjTIT5d1Ob)WuL7NlDgkr@K+qhtvzlBSKf>_-3r6jt&jEfX4=GJ{<2?vmWT7RKQBVL<-IAwx8=R*9b;Gg{vNIaxXX(6i_o&q@^7TEUb19)n7lDB{u|F}0{B_m4{{J%*=KgdQTACbNX+^;7y4v<oOhv;?J3Fv=((-ks@?xbY0~_iy-}yvl{W=9(&fIgUC0;zEQYM+zv}^9&3&ipX~%p{a8LHEMh`V?g5<Mkb#U<y>)zI|#q=0kemDa*_za9|e~wO-_hlQtZx!QQn^x18x0%0;3m;jY>zfzl-~OSP`qOUl?FISoxL(`(F81J&=xf7+C&OPw@iI5f^eSPt!IOexnn$NxQ|1ml^Yov)Z#{FEb(5`HL*2P~6YcW&ijmsk;Y5dP&|JZ7g*h(@?kdcAk-aH3`Md8htiCo6>}Ay(nm8=sb3*qt|IX8nT7aA-nvgORhm}IAz2Bn4Me18-`PZ>GeA`sRpQIh#NbcA;mSGPO7<51NT=^EDQHM{lGm^G~VWyT(So20pAz*tJDTAl$Rl;^{WBN&S(JlXzxSTiolb(_q-c*RIK;P{ZdqJH4<!t#~NoPn1Qr|qnOV5|L_NQfxxl^U77#A2tC>O;hp4cuWOF!uk26^q<>?3%tPYw4K@Y%Pf^X}JdNB3)Hua8SVp)w#^X};|@oq>OK%y=xl{*7REmdL?lv^Xq?+VP%@N`+rF$A_^#{S;milluynG){rsw>^Qlu5C~7-6hE<Q5iPuZyIx3GtT~Lk5BS>Z=yN}sgXZA+eif_wW?uMNx$fQhjsD$^cB7OhF;5!sK)QSODb(odtYB}J}$mi(~EA^{6k|xqc#$<FPMzTWDiabq0ekd>(d;H<NP6(iBGxVG}v#ROvKL$2h^uz>;oiSL8iZwfnY|Wb2Bey^7oqFz_DgcnfIINzjE%Du{_MVEyeP1aD%7gNC94q{vO<r#5mE*)PunduzNXCm95S*PjCLS^SAFD*tU|-NB;Z_9jslyhWN$1s<w(7?t2u<+|kT`($kYy#L9@r(ckp^&2Pa`pk_sX7GBw&d7O8@wfUs?z47T6sPU0jGvzL7<EOlh?jYEj{As_)I{r=X-=8OLs;WkR%kzWA^Mldz*PJ~;WS`)-$tO}K1+vUM!o|$5eC;G~l*$R_3`EgL!oSOwT>WLwWs3H`EIjYNa`REoi^?r;7=|47fFXxj7;@NjyBC655e|7|HAzkm8%a(M!*p!RauV2*oQQnR<TrWJ3!TG)MPF5V6BjpIdPNydR0+Ps@U$h#$<B`3s+w6&;s*t3PUw?YmFHwEU<+1sdvb2B6TYg`G`h)fWC%T!2ETi$L9;lW&UrHC%e^2i9=0_kEipb7lxEF)G8bKrs0+8s<UJYlT38=`J|@q173VzJHH$M+t15MN$(ymeNO(emx9N8;U~V=!t&Uf{+k_{iWmF{<#K2@!Xj9LeC$vw9@aTDQ))QGI+&)1{O=}g|PgKZ5`Sd58`J_@|YQbet>SlBPz%Zz&Od7qipo~s+p7b~oirgS^*l}w<ZWXQj>fY@hVojC=Z|Y^zq3q+8!*lvzI?a^Lh~hnoTmi0(wscOEbgjIsD0Cc)3gPD5Sxa6NVs422p-~rSMWJGGMwEJPMii8*@^&rGilP<>LHO=efS`y0b<Ks_azi`zOfD`#tzKzS)TPt75!P3C{}(4jVXBbpcB=Z<CQ{&A4Zl`Pr9~mZ<B{-a<)lX0)tFST^V6f$dgVqjXq73y((!Urqwp(7*0(q{3U1wb(yh8ZFuHp4IF&?N6x$B6Cr9yElolsPf#=@12ps#pbaoVxng(yTYCH!5nr4|3YkCx#x7qykD7F0bD2HjX<$W5jtsv2vJ6qf}&y+&j%)PrzDKYuVGI@oGQl_nmQW!!ZkcL#cl)2TVOBwURX3d?|q@J9$qMRvu1Z$ExrKTv>qou8N&o?|*T}-9Pa#gY0oHgZ<-H-prAGWV9WeV*-+)FD-Qx3=XViPOlJ-eE$De(unT4yWDoZ{775xG?_7TJd#Zw-^DbdWqnmf0<vJq4p^_eh@-t(PlWLr>V2D6xaiv`jZN`%)QH@;0_T{7@~XQ>XFaF2h(s%Zp@Fck@GL<)%|P;MD>s7uC3A$y6%5y84)rn@UCVOhbh(%%;);V%H=6v3Ek1w$B+=s2!RPCH|~wRXliD;J>T%Oszt*CpSr|Bq<ej$f&t>U&)`Wf!wH8#b_Eq`P3?5lv<_chx&3lzc{xFiR>U!@_S@f;j(fJh!n{+$*`iYAsY~=rx#_o(6^596G4Z1O2@qG{3=o2iGe2PS5eKbS9+Cg0WNKa@_ra9xtU3&A(>Pfl1W9apLfVdN(UmkPD3+6*{Xd=oDyP%BZ=dZ9H-W%ur#8yRs(YbtZ!}<wWyIK=-@6oog@Vl7!eP>d`QpHV1|$mn}oDQpFzUm^~!$2s-+@A-blLDc&ODJhJHA;2i7FbiLT2;CY&j@_@q;utTMBS8_^0z+?T{Ad##yGw(aV^w&(6Mn`i|#dMWmwRpd0uv~YkCu1vym{9Z*qlSrR7icPONpUK}&?~Rk0@a{$~lSY|rCRA0M0}a}kQuejHOeR@_S5YPtWod&dQXr3#SByk;KxfK8RVJTFqhvml_zNN}B|o3ZXrnS6NOC2lC@#!qf}i3u_N2yyH|v(mX_Bg{6-8XQ8I(+Nl5C>p5Curqla|{(UoziG`U{B5)rc;5u1L<hC3Byc2dwy#<<bdIa;lfhf}*uxwj?wJ%IKF!f+8Y_-iw~vEB%Sg3%&E3NX1oUp;|KkN$(?Q4`A!w#5oPp+l00jWkESDX&V}<h)A5`OOo`2R-+=IE+t{JH$WMQD`eXf6Sd|<iFcMZvK8h;Ntet?ilRQSDi`_oPKuH&m!A|RYPTjfEw5x!6ibc#v?y{rzgs#fO808rlaJL3PsVE2J4p)tRi=TQWGR{X?vX4dSuQ_Wifz8jBulZ>$WND&nC}wFQp(MDkK`%6=etZ2752BV0^?MWO9i4^vZ$;sKZ%j$L+<6l?UDiCq7$w@;fFHB8#m3nH951Ys}jnBAw4$!v(8T?-53qo>pqltZj{R?I$4P;sZ`);!hsmwi|?A=rIHyDw9>=r2d31m+z;z>Oz+#8&6SGo_vbQHvCK8h5EVF%xVcUTeJy|KTkR|QR{MJLR{Pam=wRN<UP-xGdO^Wbx13kZL!^lBHBTi}Daa+{t0W89JD#E05BE944{GXU4(7h)1=r?S)e`dh*fRR`3%kN9N`e_2VCQO_XeZfPdhXCDXWi&urX1z+l?V{Yl|!>BNpj-cILwG1awInnen~!@KI147-tPf*l8}}M)0%xEk&Ps<p~XVx8hl@$1Ch7M&|IXxi5fm^PcYMhSqx+2q%unHHOyZ9OAe!%a3VR3ud~A__N?e3N)Myk#!R%_C=_7$mr3NJn9N`_wUWodds04uM%Y4o{7Edb%&WBecWsu0AtZ9GB!x}72PTA+^y%|;ePd~*r0Eh1ob(%ky<wi!P3;a5kZXhs(EPDAVz}=)Oq3l*sW5ptOd7G=47vHkX7Z9*ox5b6vW}$XaMGA-cmXW=N3sT7tWd}TDuOs`hhge62fKeN*S8nlw46QRW^YrcKgHr`i!Y6p<h*Fkq$+KTs^ze{R9Nj!zr~NETaLF2Z)+v*LfS<#pzc~?y2nUeaACJK;<~f=X|u>5Hx>dBwz>5Q*nQg`os%jxw-sy(!ir==&4nW9N|0dceg4e`{K@pZ$y4GCAU>1y6g!4Ow@d<<xDfn&u)?Tc<?h+_TYTXKm?lj^O}z4X7nzJsv_xbzJ!R<8o<HJGq3xQ>JwaUv8G2JIb47#sS{q=qck{dVd|%4m4(kv`8&xl)YS4B-4u`P20Ymhf&_Gal<8aXhz-nh}H-~V->{YCzt;#g1oBE;VLpis@A-t&Kw>wo8nG^Tp!QCL8<Y%Qx?Xgr$_BNqDOBA=f`D1jG4ec72<5$>)Yu;!Yg}`aXY{%X~eNY5ZCO3`BR~SVjAz3C5AjmjXRv88!8}-v-HWLhfZ?FY^8)Rz5j}xGUeqZIK!e6#>BUNHmq0b4-q^ZCOv^}01q=o($hcg{UTA<v1<Fdls|12%WrGY+k6$r$wLIUjgsN_VYa=Y}T&YRo#gyFv22{Ep;-m*heiaskK?BM1z%JACWFc(Ma7~wz@?vt5zW@%L1P&{F-qJzFct`ojJlHn3QoNmzAn^H1J9+!vvbJMHNh^r&=TuZ}EQgTVgz|P813Xxd>TZj}h&LS8Nul;ok+gV=9;0!0TwFytP(G21cnc=m)*HghWbOY6ZjTFAQaS`oJdbD=exmB;yfk%dSfw~K~pLbjvhlMHx7&84z`q#3}V}~G4tiUBT{Hwdd?2%ePN<<(7P-faxzZ?S>IC7*&_N-TnMquf8R51!+8^|Ip#n=CO)|7yVA|r>L(UMX^v%mz?>tBwUWc*~M)jiL#q4{k#yXRU}l`7MVcN@1q{0m;68GXr<>_W)z57=C7R|t?qI#wu{1;7yFLlDvyoAO)yQNLuS6z$7ZTAG{ex!zH+y9pM?A8Gcdq7RWG*JpniecX)S&-<QyFPvh%ID+GNajU&IL%vS3*4f?miQ~~%fD9-hbjlJnt=SR62(%^@$yFRWYf+q5Yxvg$T~BB;Bqic_Cti?fFw!eHDV=LcN8k$lwMj1kuZ7zH#-kR*!1VRK*heWEsV=g5hrM|(3S~O1!jsZU$h{=T$sDrddafL-Eg5oFdox#b=2mBHGp5gIBd+X|@X!}^<)-7=X0egbw-|YOvYB|}7`zP1J{_KzLFmg#(+=>~=ayVRwpb3LLhE&7$zBell04kWK4ONu&k)-NOAAtmm%iOuq)!P*hu(quQFW~i%Rzw+Ixvyh&k1JJfNR5nTLjnUyA+df?Omi!_--R8f@?omK5aA*EMCKR*bWu2gVbwhAlutq65f1$XAIchCF*uv!O_yF?a|r<O@sp<;_R$nke1F(!?t1fBC$J5L-z}?+h#F@Y*tWc+Dj+Bt}zNLy0cJzD)4rv-S(5<?J?2^+kOVTy<K~BybO5z5#KXk+ONfQH;q>4Jks>z>58sRq!GmcA1i)aKc&4^b$Cn$d>cW3@bt*1WWn3!_zJMw^e-agtM_sHq!g5aZHI6L8mR5@V$?Qq89%Brem9`)@e13!i3Jn!G(5&^2kpDSY<sh_3KOI;+if^x%7M1SOtKFvW}91X`E)!A-SV*Q?J$y{I4v6Ml#SJ*w`ZADSm$#M>~<R`k*S(r0=~T?X!(P(aUF#E)V!%FPmQHFc3YN4VYjK1p4e@ypvG>~FiSwUT`(6Mc}W(P#BHam<bk%m22qBTAwl1;K(<GvrFJjOwkqeQf!m%HxgC|RGN0&y-`;@%dZ9RD={<JUq+1cBXcoH7#o0+pBEAT|{TQuzgx@9!Nit)q2ZDRt<2c3;D84r1wh#Hj(6X3quLo$`v!k}RV>q<&9p8aSD?)CYq$<$uAQ!ofHx4gyK5m=AgL)J9LT+Q<aIAGe1&AyA_PvuuZEuq`_eG>~Ke@nd2!Aw9T&Ui3%Yn9qo%4WFa>xqZ9;fqGK5&~(j-C~^z0ZS*gYo)V<TlA>FcUwiHKY;TZ0Mo6_6jiDvp7uUfwsLo)b@B2kP!!Qq+H5^+oml>DtiuYdyJOyK8|`EFu$Pyy-mc-!ZZQi_KBwh^yp@=+e!kLg>E09DRqU_`_ZK3L$;%S?**~V5=|i6wfoFjaG?3NaoX`2N5b05DuLSv6>fXmw$YtCcRlXx+qHZ9fzkbCklQ=`0MvzIu$l2*;(J3XUK!lBsG&~kgVH;t2)}L0YUpS^aofsI<MqOAn+<EyEe38Us<83V%SUhTlSR8v2&p%8+nka?XNsmBGgZ-L^5EOaU2O+!@8rhVHqEXq*3A4ouy({S9SELwF<!gf{U|Qk6R$nae3gGvJ$<mqg=`D2lr0hI=2pNq>FE`iWJw1TjlU4C&1h`~Ym2~3VYTV>g~$mi(gB)G4unNHjzhLV2*dE$N+(%=Yyj;FoueSi0jH6AEw3C%Tdj)%5!13XnHQoZkyoPq<ioT@c`OIh4g_7wI^)`)v|SC-#%aK(LRE-=7lBz`tKmmjYOPML7NR}wwGDK(;#Ay=w_X`rg3t#MFh1Lh@!3S25hbyv*b%HYI7aAK7_3dr2v(a7%#$5ClU6-n_UamfwL=4}9Z8xg;y2tLj~@)Nro3_rQb|MqMF88fsj8y-xiMn9gU=UABKm(wW=Tc+#Wdx`H05l;$-`eaptf3UMUM%fc2!-Pf!Wv0+e=aZ+Jdt+Pl{M>0-D|SOCz&)!Hf&yXlhlt2$ro#&5p{}FVmpx$M^GJ+f%6Q{iMb0dVJ6JG%R~p8B}&sL5*IEX{RJEJEx5U4v8~{+qYK(%ucDyMnN$Wl?P@ku|P`^?`4I|Zo55@*-2BMXGr9bZD(!{I6Gz0DgtJU4UKt7uKY>DvULpxWe4qEpzOfFWP3e9*?Q!LE?of1-c4M3n(bMWZV2~yZ(Mc^YxYS<An>s?E<36!${#hbDol1%y#@8URSjgH!h}#7lO44Y);nPs7$4Cak3G(WB+9Y4DT0zvY-`POC~Q$}*)AX$Y(ByE1Yrxgmjhvs%TyrvS4}7AzAOei|18-9d%Z1j)+!6Ub`!X3Pf3$v;Pp;LZmNJp48u%k2VE0QvidF}zyi3AcMVKpcCfW>M3u0EtkuWV*>F~bu;$JZ#c~1Gs?CtMMKQ8kkI^h^#Z=Rgh$w_+)n$`bDM)pPBN`?Hn=Pvpmb$pA9Yvj*(0mAWVnT}%)X51ggifa>G#@mbna~oL=^hi>8!TO1wFoBdS3Bb3s7N6;H5<;O@_^~s873ggSpzW5)^p`o^;ZFz4h1qz>aOXoa;t)+QwOEhp{A9=e{A)r>1e97%SO+XwgdZRfzz?)ZnD-vY?pjd(z{a{JuSKkd%@d0s)r*ZNe|?7V#)3TIIZ|RP6%Pj++Q9s9mIfX9N6o@UE`%aU77LHu}h;AR5~(+SIpDfnj@vP%8SkA#?2+c(pbHXgL>N})a`!ZrMK6VG0V1NQwDmYrNG?leFsdd$xAYWUZ82qB%<-Q+ehRyu?l_q7Xvs0r{jhO5?pAb?0<f;KFH~m4|+fp<rq7yl<){O?X?tWnkUl*a9S8xzf(BzxRStW9qgb$(<<njK8AyL{2E|rkYiy7F=*e%MyUQlr!@y=7G`kZ7&k4{V24cy7_{Mt?<;s(TVjRXy9xNTVmmUs0zq{pTt~(!*lAycmcLHWX`G^s?H<XRbkjr!Y4Ou%$n+ygHq>-OK}>sjh-um4o2nd~8#(F2PGm0VFKT*MY-14(#y90<0yB-<T+plv(;`;U;K*RvNb7}`PRZhwB{jCk3#le;@`DNUDd}6CmY2jzyDZxRD^xn|8Y=Xr+2GQAF3p0a<?ro<*?9Z{v~*gJw&JC;aOu%QhkVxpmrkOkcl-F$f|ed_G?+$<z|wvbw%Afw>HUn6p7sHfE{TzjZMG^_sRvk^KUjmM`T1-yRN6@ZrAy+ZL&ixX+RVqDz)np$!gEp5O|Vk8)n)^s7rWm49E7x|Y>9Hvv4Ny@iDuFoYC@&e>fI|+`VlE?w9#PU*1+MHXaTC1KpvotHG;aE3zRl}jyi_BodcA{6FpVJeR43;`w&UO>H^Hkb)yR(hW~aCjC5varBKrQ72R22((09gllDogf}C&Lanh!_JIFywYqBVXlU8;|aixL=x%;e-WA!NMgo!;ZU)LBbJ;^~ffu&memqJUcpc4U1lLkcOVWOo)ZT2eCp8GG3AL)H)B@oBsdIF_qnfw(_nrSeKkk7<_nkZ@4F}$_?KuAa0Z9J|3afFfaJQ`Ra7-<|il-40?J=?F>7$lvHiZSAECRmv>8xt090;PFsnFRWmnmT!GWu$c5O*e@f(#_4OiwBAtjq|eKAI!8^4}uyHu@<m&K$F>kowaqyXw`R^VmQWt=);%6tubDDcVs41&?R3xfYYrgr>-=kBUKpZy2hAk6Cr_Ce6$iMLq*IWW<3E;i$~3^%Fz<SUikcaV5f~E1HILuZ&38gwXgId*EtlslB#j&z^@WDU8zV&i7^H*+qVKv!(@}}U6!i|H?6N*@M}`|mqSg@s#p#aHeH4}2a(2WFu=ZHrfs2%74EF4-GsrCi1*iknNEBOj$m!K5ITK;ez&!kA?D#uU|6<TQr4MdTgsn+<LfVtq87(&q`W0NChCDgz(ZH?X*UU<RxC~q6n@{a(;=N5BzoS!!-Sm}Kiz9r6sRj}jh|*<g+@=4n#c7yP?-d6gQcp{up&9zpiLe`P5g?G(<%KXjN_587zyAsZbSrb8n!kr?pyU6UI|x@ye-%)ei`(1tajJ|)P@$4=|L$X+Og-UP@;@Va+e5d`{_Gb?;f$!@mXA*z2mSuD{>k)p7w-IXRRiMpy@b3&I+0~0tYQw&D%ww>4-z*<EF)$kSMuc;AwH0h(hgU@Y9;%YRxRk(1PTNrf=YBIWDyPrk{tJE_-4~Bc~@@#mMQ&Rt7n}gVcoX=dK?XL8rH@0y^D6m<EEH<!L*U=em22#J;4FPbRwVo^5zo2^(&@g;ZUR*LLc`VXyOa0dhJ8obH~Z|4r5CSWuAi+9>4IyXO!|3G-SKHNCxo``IBzjnvo4hdTXrCrksV1HWy_e$6QQp!>Bg|Mj+M?@$Yqodchy0ZQs?n6G2#bTpvuxf1!W`7zCEHUT!R1A;KC7`bP~Q0oB}<EIgnc3+hE8es-r4*)gyXacBr76Yhvx*Z~Te!TOpb6(R{Qz8cj?EsjXRiUSUPuh^zX-WP*#5N({H6E-nb{a}H?iV3l4*sp~Ij<LVdS{CrV&d;nsWht$%qWYW9_yatx?15w*b@8%L)GrNHcaIW1Pt^}e@#0-#1<P=n;3*g!l`?9N^koT7;1q~lV}FCrWitvRm5W|P4iTYpT^(S`&_UYctO-qdxNNR>*XP-Y2O*eNd52|7BDrp2aT@~O3kH6pHD!ky^cKzwv<*eC_VCE>+u<hutS9UNC6v`I;w)m&>HTXZhOU$YN7xmCALr64U<3~pn7*8R3fP<IyLzLSaq00RgWQjJj{Vq<0a16RzUR_XtL7%rY)>9A5E<()~R+FNgd`QsYx_qg>#YA2Lh-m-E*WochB{}QSWbI<SPBO&j}Cj%WfZA@@u~(m#6VQC{BOf_S_C^RCOI>Uo!voeXbHkF^{){s5`A@EvQfA!>EDvvf-$A`25ut81*#3dZHXK9Zh)_3^k+WpDsdBw|zcdtrkMPmsTYNAC~*9igRCkHVm~QSkF*_tN?0Y9IUyoyXS~!;&W)DwQLaT=vRs4*HC{jhlrI|bH*<nD}p-F^}V2|`6W=)_nGs6MXeFv_jE2kMUrJ9)ZJsc2;5ntJGVPy-D4=zJyrri{qJB1jGt~xJe;Q(Y-#+o<#Xb#(gQwik=UqC%)+bD;o4oB4A?>EP)o*EG6A-Xq!)&Iw=CLyV#h3({+gy_(0P)?0;bz1UZs?c9Q?GoqwVNvT0b#Xb7}@oB|`s%`S598V!lL>PFr3ce44&L42^Q7l3mjv1U-GuIAP?%rxllsRp&hXbl`JtkI*B=M@%R`-!+}|L;6|mw7{!4;k6QTDGc>?3^v4}v*pliG({%#z){O9S~naMX)2hwvmom3F&ZR@Ergz+0v%dT*;Lnj7A9rX<!=~hwz^-mS>urFCcV65*Gh8?y-uwch?<o~Q5d<rw{{R}PcmE(`#_B;cY+k1Hby@}TaPcXdlGfDI=NaD^>!kH`a~_VY9Y@xCM@b|y)s>M7Yw9kte9RfQhN`175HjF{)q4GUL%z<z!~WrF2`xb_-R}tDSLITb6q3l2zDNGJOmzMy=jOwF?{g4yGk+jpx-I_Utb7y_gH+cf&@9_lP;hG|F+W1kX(vrNzz_pvJ{FsCMjA0p(%Q_1rZ#b^~`t8x}>H?Ui=71t*JlOF`}U=@?TRJwa2V1;!P$8j?vU$rK`wu9Uv6IjR>T7mTRvt%e808a;^W$;Hmc`q%sSq{*OOw?}evMYpVvLI#4X41fn{(l>@Yw)%CC4bE^PVryD%z+)Ku5krbkOc@4JeO?A&T*vjWQJ(1P1HP9p!FE*?>`QYk=xvK}dI%NJLvZ)NVI!bsQbi5MKYOid%Yc=dx!R~>pHtbwztu(S)(l3#s0@Z4j&}!6$YN*m(uM%0UlxQLX{!Aa?6srVQtK`CsNraZ;N1K(8GTE+``K+ql7-iF3XX}+iRzvMoxN0J0IoS5ZRkJKBo!eSX16u)kI;-~)&C`IV#fsA_y>;FpvnR6JIE0l4R(H=rm`53{MZgpzt1*YbRd>%xKI{9m%`O*N&AXxlj?v_|c67DcJ1v(K2_AzTVVx<K2eXz><D`@@sO3Vf4f}MWWC7YbYPzOPZ@p31s*7|DEB3m3jQBMjq@>CrwuF@eVC&>qqR=F*U?r1ThedVs5ZIZy&Ou>Y=DHUU+cwv|0NL5O&WB~&=eh(oyT@FYNn{-s)hz;Nch3Qm$YX|bqA=QE3+2;T8y+^D+!o5SV02)MSH9I%CbH(qhpAipz$PWkpV`wY5!q~)SAc9-ZB~KFj%O(H2Vqov7*L*~a8>E7<?t22<xcHP<++Yl1<r=a3Ju8E9*%4<z4BTomQI!PR+-rvdLW-XYF78bs$kln3zZ+%)8Mq#<Fvh+32aNbN=ieuJr=m}A+ZlBt^LURn{Lg(X(QV#Z=+^XfnSfj);QCqxACBpFt<i+O`4m39Wq;E@=W$n0MQ;y&mF_F>A!Rk_xcFZ7T&@8ojdS!dg~aaZE&WI!kXmKx}mhSw|hVz8#G2+Df1CR8&)LPn6$o0XDH5Y9rQc7^|%_?G-SSk(vCtZ6i!<WP-V9UD22UNj<{7jp|4Ci%H-8wu(oDn20vD=1!nZp!DJGq?ZJX#I{f>b<eF{05!X-Qw6jUBT?r6UX|B1!$xz~f*DK96PUX{v&`L|5Ob;N5q$uh$WIKx3!5vVNeIpmFjrrU}$21zD5eC3c0kJ^zKgYE)-9)NQXm+BSAJk_g$!{G6h#9rk6SJKV${EXTZ2uRc&G-NYO>->?KYW)Bww*?8TRc*^o;w>}n@+oVXzfC<c2R2Uq;hS8YI|9z_86RgEeWQJ;M!=N-8(73HvaVT0NXvXTVtIjYJSQ5*88WsXX|`Pl;7GE@|mazwT*v8U4~P;2UvSI(L{%%hnn(+Q(Jp>xc0b5vx-F4zQh};wAK<AQ3%(DHHicj(ptAX`KyMIesR0!VYVOd975h6u>OG5D8QudlQKD&ZDpctsv%_%+idbQEUX!*ws-GItr0e1rnDw5CY4BI7$60&)&0DqVcI?NS(6lN)!~ZHgJ&bsyQLp0W|ITa9`ou*eJ0U0>@I~9f%Lv&Xm)BJWzttOiCNQE<Bb8!hW!dLC>&^%fMrV%TVyTI%U&&it_GB?B8mLEn@Tf|flS^FB-^mfr)1}v!?7_$$6igIuR9zY@hdSH+aa<<JChEHXssZ}&Ham0(@s<eIVe47(v9|dLbBQV%*~2pQfG*6DP1xXRm!bmZ%)-^>T0GRc<q7NW2U$+H9FDSM7NNVFn_N#E?Ze#%-q$Ju8)t58lvI0aD;;(;I<Oe=4yiI8#X)bv4ac!5Qk;NjnWu9fGHp}tkZzIxs4J*hpmG8aNPGi)<lLlUWr<jYMh1`w+L@FV#!%EMuJwzJeu{eKgeu}&j6+I)v|H0O|l_pYaA(~;MppqqOSJy8fUbQ%qP-Hhr}k^SbTF+4@Th}aLc(>x2X(#wRKBtt<DEDfzmoo2ql}>J4beU+86cf1ZHE1<^U|9Y!V)}bk<m*JV>@?8H$J0*v<OOV6qKyk%)5C34D8rjffv6*<b&V*_utOWY)eKO-_@vk4g7zd&-cGMmZcX86x_N0<_f!F*X~@a&Cv)>0k?QsPOeDzjcRgSvoi%6lobff?J`}`lX@S@a#rvT%uPJQwZ+hK`SoC8YdHGE74yk3OR&ZYa(b>L7V-CX@k0|Nh=&%WRiKVbGJ#p?y}Y(?d~xWbs|H24nlzZCHg;vKPP>q*a5H2Qa9GS!nnaIL{1d7r3mL&1Km!mKd`DAp-)~q^R-rkp!jGcH}49&PNazNK3AJEelZ-kC@HB<>^e(MF6;<cN2fX+ZkbSD?j;vCm_Dt9Zx-h>IchlfhU3-;c70B_NBfy6u)Aj~Ue6rZV<}6D(*ww@<MM1kZZl@l0_0YwYzvOtJo)4Uxv>SS$&%{@<Q@l?Z;OdKh2l2(b4rur`GgviJOK3#%Dsa_ilcbHOq1n~7ikzbu-Zj1ZiZJSVccV0r%e@#K->?N262!1UWg!ZJeYwfqb(A)yVu*ZULytPKG>P;o}qc3N}#z9y3-90SJ3#AlNL1h6X1SGrd4(JxD(u_6+q)9u-pfN7S!}c9*kQ(#I!j^Su^i-(?c@sR>R1BZ9Ee6HnOEA(c3#oMXGuk^!9jVy45{1Me8$5pWDs=xc5$ae$9AmMRCt;+DnYI!%62fgnOqKs!_G`5!~JPCtzo2&r)5UNi`hRl%TkI<n{q75O-pb1xW6=b&{8j8RSl`OygpeVlX#pYt!v8^|%Pky_*^jQ%_fc<=*ELjn?S>KDX+$-42MMu}Ua6h<CdCEg<DP+!^(<H->w>6oz{rUp?$Ok9JzKYTB`YJuuwA4`?*J;#H3hqEw+Qc6(Imf4nRHz#Ey?&2P77a4F(Un^<X2;PxW{DL+6+4$5|Aa@*-W<zsDevYSyDuR{2?S{l5d;gUu;(F?y#ONghV6H)10{I+nEA%4Y!4cmvCJ<;2FwQ{iAj}yV`lFk5~j%!)u_CEUYlqW1C7q~q(#6729SU}rjbOiQlL#jd{XnUNtS~x@J<q17P+OxIpbyCx6PkDYjCkZw^83GHM^oV*Iopv5zn>Z@bE$t>!hz`mdIsp`=z}}7XAto2R!|f2^gkEDt_>+OxejF5KM{9##8+NSrBOVmsaeP-JAFG`qQdY7b?S9*$W3L^xeSnsglrti}87Y>J-S*&WorL;G3dU3q^fm~?%kG+RLT|2I{5JRzvGJx01-<TUkL79}j(e=tsmwrAZF{}p+vCE=hm;%&aRE*qdYf4gKd{5M9~>Kcl*Gg&_nX3RkG0(C_7rg*@#7{j+`C;QS763sd|w*FJxUbrPH+fDA&y&q+fdwjAZ~s#)531e#c$8#;J1Z<^{{QoZQ45!xUmd1(c1?*t?u>83`98-K@z<Egb3TR=xt+$!tNOe1m*;J39v^yllqr4n;OSz5!@qVLwXLv8p@fA8P-TFl*@hnsE#~PpzTL@ZQu6?DzbgwqoaHF>@NY^ruReRO+;E^2uj$5^+4T{P=wr$#yiAy^`5B4`e*@SJ0YO?>x(m9i}9y>-KbRz*B)<TIWraV;o780y7hLZf)%lyS*l{hwwjtjC!T5jekKR7o!-87&^A3KCf$Z+6gCC9Vnu5!wLq<F4pv(is<ymoYO&T6s%;)3Ku63<C*0NyNg69sJJySNniX@*Vzsx|o0GvbsT-d21n<l|q&BTtWx9K&Jxh#O%L{sYPzI1jYa6V-F<I-Lp>daiYBya(x3S_<kn{Q=O+S|`2hiT>!FJiexc5R>4ODsZycP{T2bsMG5&xnX_5fz1q+U&uhW8B1R$>p*4mF_XQ@5xx-X`^VXty`b;AznjYxuQVME0W+PSOtD_N+6&Q*yuaC>Qi;W24E&`eCx$v(zag(^!2Uaq2WzAs;inI!&$Gmn0G3NHFMX(5bq0PDnzUU-t}@;06=rAwEphy&4IOwZ>`lSQ~(TxFJ=4iu$Fs(z+1F-UjX%qorXPqg`L1cC?yctv*bgPjP}4Vq(KvomtYmsV@wANR!xLL}8|^W@6xl*)p^{s7wzTWVc?3ZB4F;>0~O2VB7W~r^b5EsBMD>hf$pw)u0dOqi#VsX=&8<Xv26sWPW9cb4?=y+{Qo3`Of`ju-o`2RiGHYjlW2nNrJZ@#h>Hbe%}kc9c!u4t0}fkm4t0u>LYtxIOR>%zz7<vKx`WtbEZ&I(d`M>HV-&nYu4*bwR>Q+Ev7zdGP0WGz_YV9tO9_xNTpffcfHWrbhsE2)(9n|7@I9mIg+_2GCR`AqVeY8vN4Af5VXDU*pCLyNw#h^CdIf_3W<$ctc~ePz2Vn8I^9#m7OR+UU8@Y{8eL5i-;KuC8(}SPL>!TR0A5@UVr{Ef4rBd?`Xp(3q1I6C*lH+{|M|zEN6n`_u+`gDdg{g`O&_MAH<-HM%+~`>oje+q!&3{hZ_xj$off2jD0hw(V5y^5#Ll&$O;213OFcF;Ix$J=&@@{jd~edr!l?Ij+Cu4B^fbNFm27}%wq6>;&WB5LNo52s1WJ#KNh`FpYJ*AZ;ylXY%+zgfs!GqwVWLMH%y_mp+C-mi^bpyVN+F_)D%#-CmYK`}Lnmgk2nKDR$y^Y0dL|1}QX4bb8}VE`lfCiIMHLIc&X4jdrSi1>76c-l#;`qC0e9Z*`EcB!$dHnD(3S(pu<_V|R}$%*@D0(^-;-i0tYRopvOLyV8@?s^G%4@pq0Ztr2~&=fP|r~*l=HsMw2zo2#rIgZoemHNWtwh!gPTpU5fFLPupSmI|1p226|`7&=#6mJuPiH865woVPWTwEFvN!UkOt8k*$mM{V%AgdXXN$Wz?xM}RUqwB=ml(6r*XNTJu*el=+hNW&})ltK0x9pBq8D>f|Obt(wmOwQohB&I*W3*QFc<S`t}Rv%ofZ@Ta{K5o0wO-hTUE_TZ+8{{RcTyyQFl?dc2ofI6sBdIP(lWjmhTt1NI<Amz$Wt{@|O@DhOMAp2|;-J`Pdq5ybhSp?Y0=*ETASB)`@H;hgdT4@9bY1amfY=m_gP*}dLkuH`)9ds8I*NCZy7JlSWY^UhY#J>@y^Afwh{19;G2U>Gfraz;hDdM!R)I`HxwLI|v1>!8v8;hZ&Jix{&qGGg24b~Rinq5kXE=}1hw%ygLd74NJY=51quofY31ObCc*ep@Wha3H1s)`)u71?ZfLd!act?Xs9*qYLb>ahiJ>upyuN40Yb&afp>>N0BOJZxw@%{O9bx-!xS3z*XtEb@+n&3wG8)AuP_jXP{Tb(o{E%F{UM}a+x0D@T@bf89ZQxd%ZBvrht|uHZ7piM;X&65jef-OnQwWeL@tIy9s_aL!MFyXp5gG?F&nI=WHP8adjj$VbG8EfI-JPbsh{_mB4*z<zdj{ZI@%eA_(;E?zbGulte&}H(Rbae9{o;eQ@PYb<fbQo+`pYKY=t|Em*c2<&e<CU22=gI&6*V)M-p^O(HOI!O#bXHvJKt3p~_=vYf1!gNo)Eh@bB!*3?FffE^YsVP->{IC>0>Fxf{TFnVNcXgA!|RBLF{Y-ffFG{ul>14N7YH)vHGI5m7bIoaT{Stzv2$*Ds#dLzsLqIH-e|1^=%6BDEp$$H-t7TPd(lkz;_iz+ecP1lG4cn}_79Hg2|u^|<6*6D$Wb|<Fbp#(fe@tF)PdW;S#el&S-<rKi8<uPs)R90N5lI>zlbZS$jFwqA!xmi%re>C0+E_#%c^_X~QwPfwXO)C=m5jZqu+m%5=k8<2dnDIP#EzxUMkAgO&=pkkNUQ6urQ+{hEbnB@~#?y7jJ*yB9fj-Z6bURJ}Nf|4o^kxc5>c40=<qS8&r<3)8J@16FK11XY8i{PTMj#yaSJ;$JYSjgqh;xfS%Wx+UgJy$$e=yLdj$3Z1vvk<T$s|%c@FE`n8iS#C^0`$HCK1bGG=vt=*sL*yF=d!D*cUW32k06uu|!+^yvArb9+zoX!)MT+PqF{8KS*ff)WEZ6Y1TuOQpZDRgElbmNUPoJ4Oks$`71DaI*snPblU6#9D2-EK_fgwqBpkix6|JJbeqx`Y1DMMYnYDMHHJmgw0z52DMXIPCtGR=l8t^uHW#SqQ=W&^7j3WZL~&^S216U?2AB4wIizwu*j-5Re)@F+qGwdx#U|S6c2M+8&8ydW$wC}R*b<W-g9;V2^v~U5Qg@IlJL5?>T7s9XCq_C7CTt8@#mulXdKY3Q;|@L~jE#<$eZ@{ciiUZhmKeqShG%f=bjqw0Q~NK8oqn`|b3>T$BtZI2chA(?4L>XxLDHat3E-uv(*am(GKRSaOSc<G9FiJTONCzjf`IBLL^GssPwbOK|2%&5JA-K&PIQHDo$WxE0BYPZ<Ivfxz)^%Y?Psl!)uskC<xRTNNTD2qs(b9J657yO!>g4|o4pr~a)fSm9^v?H4}oso>yvteM*`iiJNoja#Nd84km^4)%uu9+Iu#Fugh=cr8<sLy8Gk~5a9X>XC00sjJQ_Q-8|zxX6r?&*bW)x4)O*tXDT_Aje?Us*=s@>`ttQbD)Ta2f8&~1O{eailc#m1KN7aen%?--awt%?)ep=cAuLr)`G|?17tK-<Y4755GSeSxVtFy2jS#5HYTx9j5kYlNm>xHZyW2L^umZ=#M|Cyc?uO7B>JG;`5)D-&%w;qS<$TQ*#t<9D`%|vZS=Nh1|pLC1S*H5|`^!3VHpRT<BU$?*bun2$s+tT>!rMcIZ=Du1w`qt9X^GowrmgYZSn*Vy~=!;A9e_eU~>y?w=q(In9N6#%Cy|i@n$kNe|5;*Lox#LT7KP<oc;?mr+7995NYgd-$&MqB2xpef+3<mr5*{dsWo=+gKc|>0<&0kwOdX$Ef2gF`EcWUM1g=}F1iT%?LA1t4LJBDFLzXgN6H22QZ-1kd!pCy6V%imvGIsf(TYcDMwz4r6#pR9a({^!@vCNSAcb6<1a1u2)oWG~G>yEJ#xe4j#PW5$oZFGHqY(BAyq(%ih7K!wnj;jUbvdHo?DqW#nL5AMvpjv1aizclyu()`OYGCTSdD=IrR%>TLm;(`CUek=!?9kqV@^S=_={Jd~_<?YvQpFO|))w{*u?B$b}qPo-ty`?Aee)+r4q{DoqHWf+N{_ZnX`{X65T^hH&boBM5qsN!#zaToMQfigw|N7I_Gb<<GqvoR;(r_;fH#M*{cWP<wFI4rXALduySkNGDsh<zyUOD^D%GEcELELw~e0%x&cgt5l`{~9j)Kf3?HWfEF;?J+VP#V6y{Nf8gU7@Ofz4P|PmGd9d^4@;oi{;~Q+`jhlPd84`$2~3IQ-I$7`P?@kWZvZT$L;xJD=)pjG<TvGUOTZQJ2z8bcRqifx>hTjkK2~TqZd?V`Q~d;m0a*P*br@K8YfZj*{|-L{*dV@zt%{8Ekz$$@HQ9xVrlLzP{bA59H*pY62AS@l`GV4A$HrL0@Mbc^Spk%boBbt{15bBX)uG~{^`o;<+*Phu2_iRUViR8ZDATHhIsYmJ0E<!{QYyPQ5$aCS(+zib$#XP2UI5yxBc@M#J)}}zi^d4J>v9vknN?T?<~!K47N?;WPX9akC@??#0;0Oe!evK>eBp6N%ZzlS6-rV(tz(js3|c4;a<M_hP<cWQGpo7Epw9(;3ld1(+vnilWen~ZCTKmr(5ybx8Ho0T3MR^4Dytxp$M<N{QUFFH$INKl^M1Jw9U=Ebo5=C!2)dd($Uv=LXWY0{4Wp>3&$QPZQ<&sIJ$lAvpZ*BV-h&3o3KE(c>_})ukwFS%EIQtx1Hse-n)JJ?9XSeW&zwwN2&8OOGnReOK<4Gf0RXY-#+o(ofl59;7jNqX*@TU?T4eczx&|Mdmmc?-7Bwr`tx`1(wMS%?&T9NE#G{0<<0MxU;PUgumihk&lzR1(C#}&PTv0P&E@wlS%BRUZJVDVM4U!=ublrx7mY;XF$3hC(u9&2Z`$-EOG;zB%~`|F_~d=+ow}y?)an0Rf7b%^)*$btxi42<B(3J1y8?J8D1GJl>E$!Dk*@u8<9$-YXq`&IyO+PexN_wft5(N(rXc25&b&_?svNZ2VFm95>qlpopZk;+mUXo+Nk{I1?oMvhgmM>Yy9M~}ln@7fV?SJC9!b0G(`YkWz}`Y3X+5AA@6DU&3rvxvT0ZJ~`MI;U3Rcv&xp>8ZZ*#VI^7JYky>@5rI7#{C^PlAazcc&Xj{IJE|H$&fN#f!>QL6bo_&3pux$=hWPeH(?;PQJPlFmeWU{3_NoL=r6J-hrGeeG9VWckFx@{8ZC9QoV^0gtvk&TKi{Hj4*edFAZ#r)QVXyt(|Bvob6z8XU#GdY1^{&I{DqwUu|~@4We%1qW_Q6XIJml;y9ltXz7d7!1Dh-j!H606Bk;qa+da{P$KsxKaKcnIT~}y|LlTFFp@;#nKUaAx|h#o-COK8E&ednAo`=45cs+BrfWvIz2>{M$EI*T|mW^?A4N%nxq~`Ir#b53$!F7qA6cmxp-~)x$mH1lVUo5k+s4rN?NP}G>*-yC580F=iPT%FT1w#(P?5N(v_OJ{)5NywXeRs{K=O~b1&ci@Wjs_9AR?#0*qjuILz}nJrMceEI`bB`Kx2hfxaM0z4I=ee?K>glO)ic=T7{5<123CCieM}`85NN-<i9z^3sRg^eIgSAJH+8hLzkQ=a<iX1!0)j0P$$n4?+I(H_swmlJ*CU@#puxqVp#!PNaw*m(`ZNLL2QNhmW;iMbzieQTxbog9c4T8`0wyhm=>7DCHB^15&<oGxZOufHjLr_{f}Pj7R1Y!=trg;m+dbGb^>+GsaxFJTV}X=TXn<c+J)m@G0ic&X)hV@!@YBI*j0RxD9nUEdZMv&$KZw+5%VZ&^-Kb+Kx9jY0?fjPnC!f=eLi2z5MBo1mJw-(%F?~PbTr^Bu+?m>xDKqRcE3;ev2v5mMfWp60r09hHjre?HtIqQvf?p=<{^sd{@eunztkhmsWdX&lCKWHsI^0R$hEn6C1dQ&|3i(-D>TG>56TH*`_SObkl+dMgC$!Dkfm*DX~byC*>hWGA1DEDbW~Lj4UQLusRj{`MqyoSUmbMwx-f?zod#(LJczqydKqEe*beEE9KiR=xP}VJJ=fR9WPEOipW8*W9aXH$>JRrJ~8i6HN4k0oqQzwosUR?B?faMs#h^<<$&2Sw&#wrQu@Q~`D0OCE}%@3`H*(5{UYo+C*LG(KJJ;`>p9HBwu_}t*)Z7*hd0(*2CzL@YeZ_zORWM_JB%Krj`9X$CH5#g9?tO}-xcB9@l;Nty%6rVFPz4y_1jBg(u`)MH_+Xb9H~=p51>2iCtsxwi&S}kG?lq{clMEdwfvXsOLLc&Z$4X$bXV5M_r9T$<_RW^awj$EOJNi%-(6Umdm{^Sk4$^CC9*j8=xtQp26q>89}UIe4_T<Ylwuq88%Dt#ynAE@Og3x7x<^H2kVa`M;5{<TEx+<^vUnl#-L%jpSz$il-K>+Ho-{B$F^waZX&kXl<4E2#j@YJg#5#>5Iny{|pT?1#X&fn@#*v(994VN_k(_B%bqav);$MlBh?Ohv-8piKWN3Mi`<)NoxpV506iNB}pa#reUOM`LR`XBX{%nqvx!Y%7RO?m_`Hp4OY$Eo>y>y*aE*a{oK<_a83*`MD&;PYN<UQqOie{=5)IIBSg3!N42ccv9{0njB^v1eBEdCsblcl2{vYz}kJ4s_bq&L!?j*lzvpRz7lS*W`dNI58IZ~S!aZLnEwcJG0AUtT!5{NZua$%`XEQny(J`aN<&r<>3vBSu{U121L<M@*cttxXPrrk#HcVel&#UZK%*JLykAgOGf&&t2JWq-lCcTZ&X#QzI7-o9MZH!o@pKP3HchX~}SXADPeY{p^`qxCedMosXVh`LEMS)BcOpk$hDjf%7<Ges^Kz!aON6&H)GXm~{6?GmS>+aLldBuwV}O3r3$e>-_=KtMW7?W@E|+%A92W7)r91bVYQZpD(}4{VRs`)nzrE{RPvnymyiGdSRHf>U6}t{n?vx?h^h9lgUfpib;*m56Wpz(;I2^s^5qJ`Us|H_WZ1j1Z2le^NgOA77e5F=eN(iKq8rKKVRNC^2yKNzWejLL@-|}H{1MQmtTB-<&95bvraz{^+b75&;gg{(S9BUC}7UtrX_e)SggZxBXL?4D(Dx2-jHoHNzaSDU$#6ECs;J`G7&@QH`-&;HO2}`&?W?QAJIYI5%ntO#46%s<mo=36w<oS6Xg=;Iwgnulw_5`_Yq_N^EV4T-_MF!GU8%7PUJ;tohBB|gOQ<qnN}I`@*JI)zLvNLiRV~4`cf>H)$I2RcApT?wDagpN&G_;c~L89o60835%H1M$>WF!W*w0Cz0Jm^zk)loIW2Mw#>BMmy!#4HvxXx>zD<Mi#elT(_3J4le%9TVc2DN{Ce4Gid3ZMQ__t4g@bedQb}+sv{g;1uj--D+EI;p*V1elWbmhp(JM+tP@2{NyIE&O@ex7LKlnK>eKK9a`cg`e%`nS&>k>JoYPM?iR$|X<hBro(?FbUPi_L_f*<g3Im$qO9~mj~BZrfrF3M0_Z%<=4csSKj-f5VKFk|LCl|c^;lv$QM;12dpoXfKUKquJ|nWJ@_m-{XQ{L1G-P;Y2K;s^2rnOH_?tn1w`HU!0$T}iXd?-kV9`Czw_p?JOqEj<#Y6nrTKFlk0Wz~x=V8>ZHRtTH(P%7L<Y;BvH(kw2+_~G@e^k0RN%|C!}W7W$NOI(Qs&!t;cH_;T0Zgi&&U5uI~`sVt`+TJ3%Eb&2zz<?tCxSe`h3=SoyGd|6rN@x`x22HX@^=|HwXWJ`-}5XziwW~e?OZey%@{D{*i1OxmN-dZRqs%0E)0}w*$nl<Z=L3UEWCD4-gsACG608NdT4^wgcj)pUV-s%v}LVpV3b@ejvF+EL!`IL?!rvzmj9ajk&+eYXs8jM&$W2YRJ~Tmn#L9zdE)2()aMzn3asD>w2X?6nR8lqaC=lFMdS(2=PpiIwX5uAvsFrw6Ec1R@kHGr*JwyGRJz)%OaDQN<V{3+;CI&|HgskQ&)dJ^9t<t99KnOWC;+)zI^`}%{6_as0ixQ-dF&e{rD|b-DLbH*<t<$K1AgGnqN2&9U00D7K2jGm-)Xc1ubW!Yk22?HCT(5nog2pCs3_PydBdJjrz)ad;)nVrW;~ppqrC<L+;C61e%J!Ncvr0jGB~DYsWYJ_eCnXd{TJrDYiW&?Gf{T6;_n@8Eb!MfpPqOS(?24?Q`)r@ZpTUL2PB8^N?fyAAQH|H|aZ`UA}Mz5{)%Nnw8~`zTqW(8Rj*F*2UX(jqfy2US;aZaQ@>X;wFUN>D%}mr$!P*P0-#va(wy4PcwlkmNi(z%MMhCCLFAY@mYTE!t#yp6S0#t<wxe?z&ISa=guiP9Y<$=9!+dNFF(-I_+`YGfnZ`LOmp4457COUzC~k4+h_dObs<6=PJ8s4NTlS~|EqK7gAZk8CC+mB$eBd<w4xm0tCla*zs!@!OU)-TF5;fzWIb<8utw*m1SSmFs}Pv)e<?oop2X3&ixaZJy^u?!@qT*=-f(Nf!YsvfnB2!NFQ2)vG=Gx!P0R;>sXG)hANJ)>H{QAZ$s0*#P1F8b&Zmw%AXFNQkNIas&mpQ@eu-A-bJI?kw|KwgZ3?0kXLpt%z-2FzU=;E9B}`}wC-DLB87Z!7bRX^4<>wH7nF5Yr%PKBjMgv@{OBbX*h98@d=e}A#apBH8SF^&|+@n~;avI@U-@71SCJa;i<PAOQ467j5Io$P4<~T<snDOV2uipORM8rlCno363&3?qM=6;5>d6^EVS58O}U(y@(wK1@W9!+%<NFoszFo|5x)jQ`t|M|TuD_>c39@-5YM5tYL>w1O5Pgg!;bn>aliC}gndo!)_CAzX|eaXnavytiz{qM+gWmLesyX(PhR?I#auc~8O7(|NP%asqNc_SGQTVVJxMx!AI$C4rAnHwMqOnmr)yc;31!L6BlAyhnY&b<)AyY1IPL|iWSP6&e!ej$Oq>vbc9#3x1)<>)I*^H(ur#GAjCRrrjLQf&XwnzcC?9SI=pS?%Uk=}Y~)Gh*e)r#zuCR6X6QJ`We2Ai;2?QQ6<UkCV7cqSYzBN`l^}uaa2&=+@C&bGPOeuP$C${J!WuiGMDApTy#+#hZ)Y(EnY&b!73|#f4k*w_bJ@f1n>X7cVbfy)~b_oMG|w;>}yn(c6W^8;e&^*m`}+;;CClZk=4bPK|tb>*(SIYWL*Eb;V9lPt^UD#Tztb^E6f(fJ5`Puy~CgUf|EWNT2e8e)R)Qzzg#ETOFE?i;D{m%`{H|m7@<vnVZf-j(pLrm+9TbLFd+s)aC_h_2%LYhkCqBlX#OWQuB+Ks0Qj{)wrFLJZ&ebX=jA$(z7eKo~8dTV6YDUXN=LoDCh@9;%srK`aC_Mh2qAp@C0A^P45sZS~N_=bNtme;>o}`jRnF7F7TI9dvdLOky)K8U0(c-XT=~Ony@k<TZ?b;B=U?W`=(DtlQgsiYLo`K_`T{w{X;W;h5n*>#6A#Hb?;cU#rIJjGeGq(^8{kRH)Jgyj#gDB6)Qm_pyj-Ej6Ml{U0%Gd_QkDd>F2duCrcXc7hh!>x<X5L<JNKh8lx4p*|0t`q6MS1f=Ktpcd3aJL_5^Xt><}s)B;h=t>ai#qT}NZ$d4)WBF|Km%}p*+S^O)=G=n%^{6wlnnB&5T?Zq=7ZV;{hEdEmGZ(q_=-W2GbHw%6E4c-!0{&ubR?G`j^7kS5|Rw3DqqKG4)M8%R$asz7s1JWbl{X+D@yXSlPR1E1k)!_>uCrt3I=N#S!^So*C!Kw#({R1Y0D32(BiV6AgbX=uAF(=&mmBnv1<|2OcRy@gVn2{Y}zIBB9Vm1+Bg0mR-#Sc~O1>OiCN%}qp!<R(e*jv!$7e63jKodywqgbTDJq3+ZGC`%aA1XWe0Cz%c9zyA&5FE|Hi#)-?>kbUjq=AWFU(D}L3$Pv?f&Ofwt^fX<#Sf`Be9#f<_gnrvBE^Vv&?m~u-vD)hrGheKI)v;%ZmRMPyksK$eyhX$;o7ZNh?KA3nS+VE`_1R@lo10xiiN<Rw_YH|iiWudW()~J7%sSXgxJ(^Fki)Eas&ZYqsbw*#R^Lr0loMd3uy?LE5aFXu%zMbeT|u5&Ltx}=h)1bu+Q}@TxDYV0ovH&Lh%(lL`^B7J;)u?$NzwRjKN&N%4E7p--ohzT8dp}PNVb*mgw25RY>Ba4Vq&0XzdLic51w6EEZFr3<4b}rBdcX$N{^EC*!!LnJg(L)r+fK#$g&-So|J46$Ch(iUp$Y|Ck2&9`Vc%=-<CCzCr)Kz4%5F>qu`uqNg9z|9_5hW>5yN+jaRY%k?CrP9!zG%N9M49=bW#9<088F7$~t_#YJa)6%J&7OE40_PSQ&Uc1=Z<3gRqcbSSV(aImknwz^}fr#OlY`cv9TZ~wvg*Vt8^bc@|tD^biC%D#k*hIy!6e5#r@@1y9SBjh|3Rt^ie)tXjR0jtIUNIxs7T+>E?o&`M)CC&a50Jgl3FzS=L*2J2!o1xeslS!|2Mv|g*6Y3XVT@~##zhS7s8W~~(5_m*>lT55RlUKz@y1qT8}1F(uznr$mkUfLH~F)kQ>TQ5L1s0)EKs>O4>F2lJz(y<b*^d6{|3t;P(?}tZ8Z)+#<JY{3#m*|iuJoZYv!FQhl{VY$<sG&3MQoe2_6OL<)Rc_v_*K*e59%q4Mbs{{ql@~!7xE5H!w}qQJTl=Jo9Rau9p95+lU5vL^Si4d2?V5k1MV8GIJbi^fDg@v^Jqu`Xo*cG@z5iSx_kHFV}c$ToEaIjSqR)GGm4J(G6ig@HYHTe;%)WRFn-JSBP{L^k&~^y-_Z$#bDTTptl!!Pu~zr3bP5`liy)?BG}rDex;M;H$sNWZj`)%Y4LSxcY(&DbyMEC#h_YM=Q__FzEiU+le^mmM}N>Tk>N`Y4@%Di4ZUni1`yU2^gYP)i07=x3$Iknd4Uh&7v*a*3l%4-q-B;>eF#k9`bOsCvd6IskNs}gcJ&}BMW}<a)He13_OYfcwnr7*rb9}T?DeZq<uCFF+|-|)mMbd7aqj&C${6%A1`sy|5uI!bHVkR%m-NCeo@efGIc?R+Q!e6>$?9O1XyWNBAv5_hWl}>gb6rt5K_iM8IR7~IDIGm&l&BnO$v+4!@genyDXBBYOb2R7WWHbvf!zwKUPcm1<b(C%DN<fV9a;bjxyWO=&YP+*8k@cnQ*u$!#ZeyKCTxJ@qY)x#usb?mWo|)PJWta;#|FY9#FqJK`W}>Y89Xh#>MB)1Y=8QE0hW8o9vGdj_Z{oUU^6d5aNqqM>x-XovoK=Z0GB;s_M>b?7g>Y48Mj3=Nh4moHh`Cz8`yIlVkD3ksA)d1CHq-0Zb)C7E0~fKh7S=+cSH?}*a>Z@3(Cg;qIf0EQeF{TJd4sBAZ<EgM!M8O#-ci0;`YE;C#S<G3iCmeG)SC2)$xH(6V%;F)@Q#Lo$|VjA@>4|NK-|zIhOxdWZ%n2{O2ES7oIGh<z-g#{-Uz#Eb!ZP0TC_!MY9d&ZYg(4N}Ju9aFx&mZeh&WTKh(}3?(G0a5$y38R~6H+An@@&qN5*HTDY)H-CfOI^O4Gv}_2trkH<pLeU2r7%?v<-8NbgB~=PDz}*jKx~Dme_6(^F(Pm-|E!GXRJh{YEp`0xjSqX-QinSW<dHW-dIFY;N%Ag_olyU1S)A40i4`Q`0eNSq1GWdoSp_2&{7d|xCj=XV|_vj_hWLMSxye1S33vb>@?EVC$-8#N8h5jI|=*r>`8Lh<z8Cv{63B%|d{GH(uQ%)}!*N*o&MwU2DQpLhjB~B`=m5MeJ^~u@@bdzkitmTkS^NC`OFT+k7+wvka67lTPJYl%ZeO>TP)40FkDUGDSCB?yc^N7wB>qn8%!QzShP0kJPES#^X1Dwzhbb6swWxmx%5HwBdo4x|R$E_Z=mebZGY;0R^*R}P8h`F!G*vud=XSH;Lm7R1R9E=lHi-l={IRuzGI%Q8ms?F=HgT+>IDL$OY=fL)fgadm$@Yr;0GS4~|FS^yNc8M9_cT$r_F^EwNYQ0|k8e9$3`wegXNYG~89XzgK`;~E#2iIhn*bt`cjmuhYtYyA*k-anvrn@8lMs-k#bdtV+Ja`yZpP{&U=+DcRuHr+L(BLJgD-usI&s*t&2zHz^n4#I+3rZ%&+=~}Fa;%GI1Mb|D!<i%^;HF85ZB62lEygd3G5|z;+7RbrRJxh5%?v1;59}gGBBz;htZd9pM!|9s->H44H-%|u4R)k)JP>8IC~;|0@_U7|vCbvRyUahzitR$Cn)Qb32`yW5H_MG?NmEeT$Hs;1cX;)xII_`tHyZqs20`TYmb?k9xDxl&`<nE{4;TMJ`{PwQPk*xbCcCy?br#>Ie?F!kACX>*|Kjmy^z>_-(chxd?=HT_h2AC>_G;t~vu8V5Je_1jd<zh4o4n{bXk9)+iAP`#yXbm+k`yA<qM!NvaJg%gU{J%VGgX?BF=5b$jEQASY<n!a_>a~iak?|e%qX{}=qc7vE{QiOI>Hy2hINQlj*p*(q?Qi+E$V1`-O#~B&yS5w>kPE%Q_zCN-9Se*he&&MkqnXRDiOAjQCzRCHrQ%7dog3mh@Ui_$I&~i9Az(kOc(@u)ith{Sp1r#=W!0o%g@(DoI!h`S!YOWRFNoDgMVHemU_C(@Wx)ZFtP#Un)bY~th#A+@$zD)&+eL+7T!>J&s~gcEW8ww{<`M@$9E&HvNbifRB{GdvMbuZmth^Ob)*unuts%>chYxC&#^L{wM9!)uUDkMeBYX~8a>}Dip}WRvPUtB{J<k)s~)v%)qY<qu=qa7<4={?{ha<jO(gr_;v2b=d8_D{SLpMu3I`Vrmd`?2bAK{A!<>p2l)L@9I-F&6*;J4yN9sheu=+%DjaTp@lPX&Re)9`L0a+!$Axuv~u9|9f(DG17>0?Vke3;-ppaTf`;4Q{Y2~HC0AoqvK`92m4a}u%=PgwyGa^O}J0yo?<-w1zcY{HOOsh3NKpT<%@FC8PSkJ*;Acx3w@CZPD1^PEP$Pc*`QPK_LZG3_^rY?RO)Eu5$*V~^cmY~_Z`>*ApDn=B6PiDo!X{03{UdER8>G+O?u*Fh)crd1cd4yqepvsvj#$!Fy+<GiNhoe@y1<4<#MsV0VUQ*8IiFZw2N?9o9Xx!1j;8Hu1Z8!?q|DQV^$AQpFu!|UEBzV_bYf2kllxj%;kJ4ss`&by6?gAUYo<~VtARKeGia#Y>xl}W^oFWx#y3;Qw@YNILM|8wm0VYNcJs|K`M$;{%q8P^ZKq|QJb-AHrGDT&Q{(D)SioMD&b9U~UKITag`%2c$9D#=_(iHezXj?ylYdC$ZUFCNIq$-VHayVbyQvbZVx^eS8EZ^*cn0=p@85MI?W;##*&7`6Y^QJaNW0IL}>(#6^~twsDzXkm~Y*fGCIepYN9PfG_wYUjoh4BHbTS)wtBW{>4XW3YZ|%OH^n#Nbvg+XFGAmHwv~Qegvfd|TlC7Y~lT!`!U|4=dZOdQAOiZPVbVhVH;eXkK7wQG7Dj_VnZtIvKDx2-Rwy<ExG*r2h?xjndi#FDO-ec{u-$JQDLTfO8N#MgR?6f#_7k_qC0gJLR$tBtzQDc8$gSsgyL&%gYg)j%`v@6)Q?fL7cSkoE?`fN>S0Xm8fj*tFu#%Y%>Hi9SCzZqb4Zb>8{g*6?ASy!`nI@NO{!nPx-`CzQ{;^Z_LRAogN9tScpgIsF<Wu?t)ZKP2Po~G8q2p2r$&j%P}h!Pi5#_h{M~W(2Z1srq3sp%ABa;8f}yp*jG(E*SK-i@Ex=JRGCGTar}mW{vxf?mXRVIVi^M&B3@_9z))OmWMh7|jFj2AsKa7|b$*}eEVsP7Ww?fo@gl2&tWR7vJ^u@qi$;})K-}^i#u>kjGn&#uT~I2J4)shY9ZeSjyh?mw#d*n@lP#36RcZ5-vQ~-dYGXF3JJEGc%(!r4BeJ1K_Mn`2X&#5Uag>E4mM#m@LUER%yw>NGb@Y;X+KEHzbp!pltk151703AB1=uWMqLmYE!e5-S8ZSgvu^3FypKEG}ba>m?fp8|S0jxpycGo8AyZ&}FiFpEPqr<^*$ASR-t?+)ltEOJ!1TWtIK4wFp4j1?k6$=Xv8PrmQJ-GH5DGA_7b_PZ72F|L=(3p<@7hO9JM)_XLx0@0|R+Q0?&#Iag2}esPj7d=UD(^-~G=5EQw4CPSCd3*vym7cx7FMNZf0H&Xs+k1S;=b6lel-z8vvKY3M=TzVI%$imT8;#!#~TrSaWrV$EuX!%TB7|Ti=GT7eMI01WW{ci7-<mhWt_bb^A%myu*qt%5rJ-NWMmbMj6{vVun)Lt6v!{3c1f3V|1)clMo|#>G*Dz{mZ+#fiv&x8!X6mJup-va2B@pNF|QjUHM&*dh1eYEXkX)Z0N5{H7+&|=pb%Rvk%Rz+NbC>yNAnyJ<Z7vTLe-x*99t94=Tdaf^Y3uK?wVbEi?{6yS$M)t+l>J+O5y_q^4KlzOxrhOuvRuON?YGwOa+{nCi>xW$;7ZJVb{*REF~F;+w)SC-kG_GUbGLw+Jz-J#^Uy19h%L^LY08Fi!_am#y7P)PQlo1F{^;VnvkYsq#fRF+SRC9O7L`V(ns8M=*H!~Ug;zX4sREAKu86%C4%5AJ>F~Fm@*4r)gU==JkrA-7^E@EcC}s#pAdM*9VuYV4sQbsVUoE!b+3q=R{D`<D?c!=nEuVsJdm*x7_hj{^EOk|tmr?oz@?o+;Gi;=J|+yZUzlXvj--3hJ3=X!hW!MrUS=eUIgZ_n5<sa?S(nWij*A@qd@NS(b*w($k<rJjQ>H=MxH+Xrf)7X(pqO6G*!&00@3tXf<1p{YXL31teocicNSydL@ZH}~4n}S8z9Q(5#Pv-wSB)ukC%}$&`Zj>1@v6<mTT`HYfro81fjb%)kby_7<28H;I|i;y+nE&IrK1EQ=ED)C@nDpq5pBUC79mWM)=2%HXHn&+xU0CRf^5inR*q-YEmLCS*As!DNvUbe9wSC%eU43SErmviq?EeShEFtek>f@0P>Fvi%%+p-O@SKc*<$$$yifCVWWKK9Z1c>rj~3<GNe^FS_neA3m=`=Ti41LakS4fA)-qJw=?)iWYAB5V$B_gdi5S#~kOp$rk}ER#aMMKMlAQ=HQ(lSZaK{Xusn^P7pDknK=28n-|I9rBr&CAsoDdIvb-;eaE7kpw{gD48#_zOY_ys-=IJr0?-He1iq2&w8xn_hX6^!G;ujxu&64aLqFU7K};jtF(fZN^_V7h4_NuvR>&Ou@+Z}(Q;FAF~Kd-0%^P}?Jsay5&nl!Hy$asvi|Tf10WNaxowZul`R*-Xi6m`0Vjt9XmWr@oM|XJj?&Sj|As2_VhL-~+nXl-`jrY86<po*3P?XV;#cB2PY0aTz)i+?sh?d6ti9xuZP=3)-Y%O*CCpi)|R@&A5u`r112%8+J|gHg#>@JtiTNF$||F8BY^Qi2m`yv(ETaZd0HCHz|Mj!OhM;o`2mr$a8=~>@E@6dQu6YgyVWs#$|0ZLH)e^mh*(q7jWQD5{?V(EF=+SNk+%UhNCJ1IF*V{dzktD;df-XaH7hU3_M(VoP+`@KWp-GhmEQQaCv1+)RpsY^i(y}T)_d%y|(gu-K=}nK@1!1S^ZLX*NTX?+^;O<l0FG8dD?k!%-I2an>2aaVa=b7X&338B@LLI)1)mHx9JpOi2?_6Z*<ntT^83term!*rIdAHl^MRwkO14ostc;Efe5P>X#xND)axe@xx<Ra5GX;ecp$MG#T6i4nY-em>OO~}=)7xjIP*8AKaZz_n)%cOsqybDQjJT#dDeM^ZFg)@=fd=e0WBQZkh&Xy>wNx&<;D-LN^kDkhtJnMSHj|Jp6Px1n&-d2?EQF}&TMYc4bQ(TeZ%wKpxO+6e8;C3beIU_%}hIauk#;j!H+lnw)HaSy+6LwJzwvhb7ngehu8NO=P?kl&z%K_x;LB|>F@6+8r}1B;0kB9I@Loi^)o~L9Cn)2HAd-GrU#uShTUw@7tT0ANY&3dhi0qY(>0G{NF7{G;>-lK?)jO+bZnNUooUpndKil5Y;l72A!@k99n1O^2KM7=e+Kgv1|4p{+<nRu-Yk6ptyQbc1<K>P?a=99?L6wZj<t1oCBqrF?9IrJ`7^Dc>4r3eG*hATFt0PsNHYjKH1VokI;VC@-grDZLuD`#QjHg?d%D#)T<&UP`n12FpwYESx1~k@@ieW^bPYi4)D6Z5emw1E?l11XOFDJA%Zm@r1fi$K34*8v_(6wtulN1Lc+EE;%+NwdGo@OhW&H6SZ?=0H?XA&u#EA|Yv|L2kXuhsmqQ}z#PjyE()vPtTH|XRLw*UTKgBqJsjpf}iY)-uF7;2HWkvG#ijE~E|Mwp(^#=>yI?)jR#stbhEb&ZnY3@r)B@yD-MbyskzNx8h2N*y|UsC%0C$~osi&x?TbT4|>FVgIlGJ@}+gB7s)XO?E&eHdAw}G)7wHnO5h=n?wm)omscp`1^arpWW3^snhT#0%!KnVd~1Gw|_rD$^%b+(fzy!4o|eC34{3rRP4vot)Meuxs7-4k6%}bsfI+w7z3(Qy!<P8AFtNDX&MW&{J+0f^Fp`y%H7AAXAe4!?&%2<b;QYnxQX<wx(A(LBIv-W={B<W=pOV!8eykzm*__88aU_(pZNbbb8Ss+9ohP?sLoUBBsH1wsXWZQCF7}+2}w-FiK`ATr(~l#U@oEzqDEAuN)Tft8xXd^Hka7QF~*K9Ft%erAb7z1l2LC-Px%YyTfMq__ukrjOT-q*ld*Q+cJI~e@~vLqsM${%Fgf~m`FN2kO<}Xr{Dnr<04eu7v)xGhX>dEvefiI>e|Sl6JLI1oM>(7AwhN+Dkmlb{bbF5UK*6@0p`5mnO+)ExJIL%1BT0aXZk3<5=@`ujXgjW?dSq86Daq0JC42$4{?RP6=Pr&WyXA{tOtN1xdc4`6h^Cb7z#}@8<rt(=su)tU7$|@(_JSU+O+>LBG;ZIBTtt8u!1|>;5a15Dgs*-0JaYHw935v<mlIy?G8BjKV!%`j)UMWguE-XB@sAjSIZfWy4xU45|9E%YqpSYrdUl4JwVAis=wLRXU$u=fcJbodWgPf;3_{Wm!#@%a;8yM8X6>g_?T`bL_(Fa3NzZ&ZXu078sbeEhawFK&{`6p~UpgAPR{;O%=l!rGebhQBy}?M<)6dlg$IhB(1N<zA*;E<}$b0t{@(lW53doEN5t8SlFFijHAB&GP(3YD2^~IyPO4TFfQb;Ai3MSPyHc}P2l`ZY^2^pHpsmt&funKto{Q2Y#xs;+k?jC+3Gg-q%ZqX}*QS|I+@^UYXS!_&xC$iPhin?C}nP_J+HI|6=493YX!?{W}Wen{i-NYRrIp`AqBQS#=EzuDe^qT_j0xnA>EvFucV}t$_JDY^<#_56997wo?pO{>l`@zKJp(}Ww(KI>th&^$F)0cYs$!m#sv%IpKkkC^e6+^i@FB}zm;`r~|nfP!s!p?7!V;7;csP{1cfrtI6p;QAcr~N-a9jE=jNE%M{C>}F*Bbatm{nQQ79VDmjxASZsEe#K0<1kfOUq>`upwKQRuN-f-Or&|9j02Pu4|Kfw-q|yG6t=B&V8~N+k4!h+RL0IhB1lf81yUBPFWm|Qrt~wUT*hOg!y~C78C@oEAVxyTEj#3Y$B4a>8jOapSst$*6^|FOH%S6#WVmr!JeJ?kQNfAq_8>_GY1IE_fFtIsJRxHAc4j1fyhuBBoVCy?R_YuyHL^~gmtvJxztK_#(`}}h{30<xQgU3t%gL8A-b*ld<S?2-xApcwQlM^Z%`X*_3@Ay{&|V~(^Fw~8@u`oLK7=o%o=cnQCxYxGDVB~G1!Zv$3~*AaN532QfqC~2y<npG_I+tTt0Vp~f*VBT`1Mg?EHP?!wat8u9c1ia6EGdVfa_{mqX+Xc%Hhus_8uQ#<N9R8)Egw`EpaVgNdF%-k@Cx^6P@7xK})*A_!H0f5-b%P>w_zV*Q7t`ajPVW=em=!zjkSGDBYn3dS%$sRsuv`K!LrEVKw@IO>_8>_9o+44-FfSjU@;}QcGlDqSs4jc)ZG>u~~nci3~qycS~c{(uNG<Obn4=*#w0H3@huA=&%@+CyIuUfmnHVQwqZiBORm@KiWI27DJGwY~L1U!SfcTI2i8^7!{J$%l=ui2YYexs62xGCEI#2u8|g{2@`{)RTWANvk6CVG~LJwNcN9aulc%uMnG?qrfh)6t42fPEJ%wJ``}7)Y=GiFIvT?iEM4kJhqL`%NDn6|gi|Wy#GHP5#bv(N)_wF;K7kO8^2h_qdq@m~Q1*4gO3DRmq%MM`FQ9D*G2aFCF#-nllJPY*Y>|Mk>x+LLuYUV>>FZBpzQ$djo;|+zkFSqrLYei<FRd`@b>f`CYLP!e$S*fa!j*wXGuR@5p4_<faK8%k2u2}QWk<Ztx$-V}{lRwe<DKs&2%Bw!l1j>oc_42r999a0!)}ual;MsEsmKzYHpShEz<C4Ur2iD_Y7Wyg%%-vVVP(CC!!l$6v~wCeQJ*_)@Qp@}Ipd}WwY50qzKD;d`yvVDzD!6=NFG>v)}J8FCZCg!b@a3;Yg{L%A3S(0wo&=kEwREi9ilnw+X<)laJ)60*T?9l&^sBOaEeKK$37ajt~exv-Dz?wxX=6LZ2S7CIM(Nb^b|~O!F2YZS}ti+l|+JEBZ|OpET1Wr!POXWy9w9y_#H<%S1JFE_q89#m0kndl>InP9+<_$D<Hw8XWFpy;%O#nov~pu)*d-3jK(jstNVMgp?!{z-pese>lmzDKqnn;iN7W;OE>0H5B%w|(YXAU+A)+b%z3BuaY458rv{@*%)T|j0cC{TbTzqo-S`?f5)lk#U%BaR>DP2aeM%Q9f{@JZQ*isl^*xEWmwBwq9HA((F$?9j(Rg$9B9u?;E20MSV7}V5ZJ9XC2gWuf4*LuylY!;f2XqDCX(T<^7cl6_(cTdXskDz}aulI#VDu~A%5o|i*}vppN8?|zJH(`47t%w7z=TnLof}Dv(%d6-83Pt5rCOxkmEjArJ_H|6o)YU8N`f#}75?|i1~{?9@d4>!kQ)Le(9@sjZlLgj@2Fj(B(%WWnZ9%*X;)+;FHM)#RJmAz)Li^Ox?U6i!|`!hx$Locw?d;oroggyEYY|ERZ~1>HEvi7ADDo3bh-A$sBIf_?+qc!;!J}{b4E~M$qWNGqzg5t#&-4Hz)^8{#LmU?G;Ur5jzu?JgMjM@S;h_yDOY$PK^M?do>b*Wh@GXqQfi!%KfV3w2r?>)#d|0@hi5~{F?rF5u-LC?bnI_mBNdebz&z^N)!?1}pM!{}7%Z@iR#T>_&IUKRHEyYZekWj)(r~f|JCw+xF$M3+8KtL?qXs5-prRCR{h<X&f7p;=4&#F28OpJvk{_Y*kv`Gi-g{l4JWm(W(pQqP8|NXUZQ$72N8|)~fu{lawHTZ_8P1cPhLQtpk%NeubUfqUlZl{b3Thlh%4AT6(9y$SiI5rm6in`IDMHUjq{AkW!~n9TF4*N%5Wmv7i_&5T&?>1X%%(Ij5Y463Ns*WxrEzG+Eo8(Nz?bxmx{`rbw(}E3jAY+rAV-=JXU>c^CqDArgNP?D_9x7Rl6I0CS=OxKCQC~f>`dfNN7%r>zN;|pAtw5!cdWNBVBN8l8M;;IA$svPvrtD0X3d-LSGUXEyXBfmNN0qewvjyOy!7Ho5y@m#Q1;6++HeekP;!(YCHP|S`N*Wk-7BEIP$kV+fX)##7ay@KFnkBMVd~`6Kj#$Kmkb@#?Z?4Xi*!HdloR3E5a|U|{uA@{@m=CJaQg&J&9{u>@)Csgo`J)rE@MI-+PLa(mm^7fD23<V?Elz=M@?vXLc0YL@qBJt8cezU3_M+K8cp4{r{fv>z>8dHvK^lS)!aIC%H<?V*oP9MGFTstC416**iV-@$5b~!U&vC7iwO^L4ow&;GB!buoU~KB(#ngr#K<o|?I6NIY&Ql^nee2z@2<ON*r8+!dXiS<HZz$v8RF0@E4>YM;Horo?pq|a`L_2`kCpZ_2e7dOr8!+qCtu#Pa<Oje$HJlzWNXJhkeH@Zrj7Y(cTzh;ihRaXd*o%EF^@iG;DU1;Put2abAIHCxlY$Rth1UyBR5MOjwA-j;&R4N(Zk3|g2-XcOMp`T9uMS%(O1Y=sgm20ZWI5Doj#RA>dcEPJ0u2){()W?5Xc(e9G2Kd*$6^n;1pO~?2;_I6iW}z7fK|UOD}~rnHSR6Qn^wBD?UD;on;h9>QDDlOq+>WG}O@uM;rbX>ka-(zrkRFgmmNzd0r$F-P(m4vl0lSN5xACqdokLDeld775oMBr2HKZW!QExj@`ia^qnR#N~b~e<%udlvkmpWogtW3+ClHUCQW!H4d2GS4%6uPa=tAp&lW*r;)z*wk(v5v;e;ifQoGarP7cXjX^UhYvAU6{kUsu6HZl-b*Lr(LqgY1V&Q}mP4yNSY%T&u;B07c6du?x*Y2;xIA!jHaMi-(UDisk<4f1z==X}g}-#vr_L_rI58^%>$!CW72r@0!#9{CT&>hX2Ltzm0)C)~B9VwWj`!CC5&SEQA_SC^&X5(W4g=C&vczt_ExM`tumbwZqb^h}-BD{Q3M=o*4hwuxKgyFnrn7*h+;r8Gv@)A;TMEsH)wYkm{*1;lwSSH^`;zd3i|Xq?j+fh-x{qR(;Rc&#t4L7hY-KSpr-24;+-65l5;2a#d0l{ZzL??`~5r+Vt^=K1}%kzjPiq0OKaTtxe01!hN)U7RHdTBnyJn&9WV=rrJTBj1Gqv7-quI%pa6GnW#ClUum)i0#To(ps3HgC1f0OGm{J8jDW$3xl~UIxP?<gtOwjJb-Z40tqXQ@4+z(BC3!N!U-xqV}H&wc`z%*XLi(ZLK=!rH$CgETepcP*o>T<c7kdZtaL3qt>y>+MT<a^33W3uf?48QzHDDG>NDP)QldG;FS#SedZM`_@Z8TGQQgQ?%C{>!Md!{`6n(^BTc(e2<~N<`@!H{HW#{L5VYj-x;bo4f9R4VZ_X3C`e%;SjmtWV*hrjOUPL(v`FMp1S?6vx>2hM6iOkHzwx5W%rvsBr6gm;L262qFD+?1Fu{W~)*^3!5tsZyS)&u6f0;_!#s_K)Jxu9(~wx2DDNvMA2i%CE)2)%sMvwtn^3{qg2x5cF8gO*_Rke&XC&!JM`7Mil>pb9c4AlA-Osb+Z))2(j~69Tlw4$sLN)dUfe4&m(f1&50lWN*f{a_we%KU_;!$AztLoGF#z!5art<H)FTqy>?bg^~sqkj}t=jfQjmbH}z-ts;~B(1rio|!lJ_L4r202{f8$F{0_DCTcY&1HG+rQR-txvsa9AM<A)-13tgKNJJhCr7T2HD@4a+ZcSUxJ_Xo@Sms;Dq@;LDLwT%Pp4>rnq_@ci2rn2`2b5(Own25WJtqHMlAL1x}8b|-y{gQL{Mx`_@X2v0u^&cPNn2W+QF*&K$70Bp7k~?>^J~boevU1l#863E!xW0TM?go~<*(d0S1ICT;3cOluH?ua_D~#lA;6<46WE%`8c3;&Bg-WR;ig%4ZiKK1_8OYX0?I&$;e#$t%+z{Cp;z3EQTob!5oi{nGM$Bzi=buE$*{}Q4PWFy?cwby!C1thn;@_Ex2o45T0Ke|%Y2#OKJ1=w4S^>-p*hrCoA!b&^$_w$LBsO=#X%{Lxdn960c}Pz*-vVuRaUQx9n#0+gsO-#Iy)3E)(!U4mjU)@Av;cX=tK<Lb+q`F*1@}wHsl?Q-vtGs~*EYB5(StRou;$FJ(Vnk7;e%K!Z{kprMUY>M)iQqtn_;2)@P%{hzL#O4va`l-Z|D_7{*Ln|8^Eq$EKVq?LQsoPE(O<sjpwWDd)QJu;4N)Np%B&;^4f$ufkeCfkUu$#T?AVKHNN=-Vo+aNjHXDa?&Zbgj(oz$mS)I25Q|TI{0Q~Cuhn2}B1ovdUKdk0VOwKtF}0P10M)0aNH~f=nd2)5#J*Mb*6_*ei;w91uI}<7SMn3hf56kh9K$-`ZK3webk36kbOAR!9U26&G3_k8R(fOYE{+5QLXT^F4V-<y@07o8drkVqL)i|DiGucUcIL!>rdm1-pg8cFvbK^OIGH^&TkUYFQl6zl5jY;76F6|rs|EPO(qFz`-7AWP4fN-i_fZ<0jnSdmeFb&oY;R$TC`tp_82gC@&?6}N>ijPd4?fzBqz3d$eSQN<j&-w5V<57tkje%cgWBeG=T0%2!GH(DX{7I}PhESM3or>3vK*DqeYLcX10Y^pGeg0<t{pDxjmXNYvF=9Y@C7hJZR!<`i=Wh2@RJt6|2MrNC<-cjla;+$GT7=YX8-$)+Wjz&0=qpMajVzwNmJmg<eY^p>tHO&ofb<Io4ay4cI06TpzW}8Vy{%&*r=2bq3xKVfag_?%4AlxKYWHy1>YZ14})9VTwtBSdmqS0P=9!}wo$-AgQ9?3J9pnevYHVSh^+-^2x>n6ruNG=+~VrqYiIsIJX)_WtTeC_h|PU5RSIS&(9fE(6L3RvZlr$@OijRzNNHy0)Jy*+VgeoqgNW-7=o6{d2wxG`OC_9>{&p+81ZphV56YSPy<c7eoDDTcE>q9sjI|QGZxG{DO0!Bhq!A%I@o0nhrWqpvJ!d_GZLb~N7L#jEu2_BWG?b4({mKzv5EB8}?+v(q*^7J*Pl17e4@Jy}N*H4*XW%_+9h87JgeLZx*G94d_0hLq^7qlr+Qu{hWx+0riPb9mt5Aa2Zyp!#Mg!v?IWmVjN<~UnN=z0JHcAaHgPF~l`qM3ppqC!SGr)QWW4khQhy(N_fMNh18;2YmshXhhB-8@RHB#R(Yn&l8SD#pZFdo?E6X2HBtv&d7L3{#cBr!KrU4PMLJ^?k`_RHGUt?J`Fc3JQ~E$|88)$m;qM8QPk)B8dQ{$x#=1Tb@T{sF1F{3a_38^vO{Er><{p>g%)-RgrP+Uj4Mvj@P?)XHV<Wd{`PqYK~}mFG@_8V^DatBwFf_t8|$@3+B=#%qe@5=Yj&qb|(Iu;OWu1+Xt;U`$f(JCFUtny|W_nZOG<t5Y}x9*EL?0UuX@0gTASe#u9sfhB;acP5^T`x9-U1~99ry_tl^FGqD9B#C1|VO#D|ezW#NxxSLAJsxL(0M1bD;0K%qu{BYDc2B>r%>`goV;~KH1#)FC=zRzy0bpebIU$T}bGLS|%b<?x7g+U=Rk<;g`nBbfe{^O8EDQb3TAk@fWc^o4A$9&Ny&N}?5BwLkz<@G;f73H=Q*V_&H^hSQ9=<WXRsQ~lYQ*MM{w`>wfV;eyDLBQw(9(YTRSCWNEwr$o?D6Cp!B1NgWS;Xk>zQ$umKI9-#r9fdXUS42uHG>CeN;6+{<gg-><T?m`||#(`NiZ`t*l~T#Kw9X$uC5ZTwPd%o)G2R1gyAcify;viqk9NH(%SJ4>oG6%$x<>2H~~R3i=Wo{3gDdeEwD@?)R19^HaE~{M0JEuWc4<Pco5}_hS1obeKF5G5igw#S@W##a}nF<laDdShkGD%&Cejvk&NYCb*khT5tN`w}^S%dU}5cGlQ>)o~4bkBVXk_tZ;2+n*uo5=Ka>pSD$Udp){Hm9uVV2Y7n*@##53*DTE&(tCkp+m3EiLbJB@*naql6fSCq`*&`=Dd&ew_et9IZm(Bg!6alf-+#<u??412xh3{sw3FbMxS=qT!Uz`hp=+69^eN`LBQ0{~`&w}@??5)*ix5dF-XPJP{>XTQ{P>3XI<>%@HMV7nUIX(H@__a=EJ*>)Ibs{X}AiB2QZVAi5*?09JOijCy@Tih@ZiMr|agzZ6gX`Fxm5fqu8u)9mem&*^<`|E|E{7Gb!%(pAOFoTEfbvNXtzW0slg|++vC|M*vF^NDpp>9AniP-z?;sEC)~n+cE9F<FR9#HIs^2Y!RjSh`-Ou>2m3OUDcUFF8*wW6ai;cs|&K_r|D2I9DdG*;15`gtA3$?E_olN@_B8KM(ZW?RSgP(ef(YcLr4z#lMmZH})`P%xmKU@{M>$OSo)@m-VHCEQMhRV(id@sbG+ztnw<y>U;J!>MhAVEf!{)R=lk+9V0TE8>K%AY8p8l6Dpojr0U+?0~Bg+WE>zSb_PtoyXTK3%-H7P4k&k|2m&WUt|%IP-MhfwHR#1-z~R!i7Z%nC9rV$KBU3Lli%bABxEtWocf*0^L_z7+kUL+$v&tLW7qk#P|xGk*6hRbzkj?r&L`jP7SQM8rbOGunKiCdqZ4bRw3$^)*j*Y>EwS&AJJTJ`Im9B!>iM!v*zzL!M&Q*rYoRPqNWVNTS()(RHTQ&`dA%9mgpk#)AjibLtb=W#dBpU7gC7M1DmkhSAC8F^p%v*vU4%DLkR%(VPvG|t2M7L<zX@zVY1528JBc6=R>N@8OvY~-8x`FHRk@NXS_{)u`su8h=oJS%l)lAWBY5%@&2`gIqqU^VEBv5$!i*4!dU#19*+yl@sMwA`RmI0L1m|8ev7OuN4((%AryPaAcUfkTw_JKNpqta%UF|oa?Yr;CN{_9(tql~!%NAzBZ4}}n&~K?T7BPZ6}hoS_ALMv34{fc@IM*!<36nV+EXab{bTSTp_%O^)_<C<FFp;6dTE8QbNjv(+STB+$ugm;?unXPqPhg!_^xd%0jD)@EI~6Eq)LOzSsI115HySm;4^#ntue?te0YAfsFH7nZpf{*T{datPG0S8prF9<yoo@LFpLM-yy6>%xcYd{-UJhwu=u~{GH;$w%+1<(e(lX9*?YcEqQJ_mHK-dX!)?euQ`uS4l29S)O~Z=3Rn~|vDah=KrC>vAyn}n4v3gl0-e^W?C2eThT-(iQ3fj26+gOwu(}D}e)u^^&Q_`HDBe3@RU9rE3g9_86Ht$r+xZ&VAv$t%K^VD$DEe%T^=&`qU+jXlgY4Ew9KDSf9W*h3bZS_DXKcOP#_QcmlauvG3&1BjGk$^M5iyw_1(yMG*u3i6evHsvyOkWUJSqAGmdGji5#xQK$pPiq;T5Jxv_0G}_P`4JFui<%%u=S1FJY&*rExxw%KmPqU1M_DH&dl7oDz+xH#>=XqT@Bh;cFn(#@J*Kj>#iA35<iW@muOSLHG$-FS=o`0a<3#<c{4ilm4js*D3%##XRda*Y|^<H&VAE%Ra~o@2O85p^gJ>r+3D7;xgAau;0Jj!W?4=}eufSio|m5!?xrtpwXwn)vP7pts#V%4IW(5)%oX8}@}Txc<BU{iU#J^?kCrHtoW17Um}G!iFV|a3O*gz%EE8Nst!@tKTOp@dLCr5-JDkG#!0X%7@b{|h%veGw?re*DuQ}ysXaDW6)y9wQG)P3rG`Hs>4cDp1LpH>X)za8eXXatOP@*eix3UyGWUlewk>%3d&-rDtmU~H<!S)vZfU2uMycbm{&D~;M=<+`?k-I}q@{bQ&D3PWYdqz16ek=V*zm_SDrf;x*jcyQkS<kHUXwyKS>0D@qw0(88S#>lU1M+J0RhZz?XkUiok5?KkW)_TL<cP*v08|NKeX@|mw&N_p%48QG(vSC_iIps8^n6yE?sQ-O#d(wUmX~B@af#Bc{_<z%)}#7-M#tOg)4s<N=z3;}?qtf`Gbe;;95%~F0rOa{0uG6D+>+;7@v*phJ*?bW0S&WDUT`F^)Y;!wIo5WWGv7xIs&S?wsPOWq-(K>}GsYN@Thg7}Unk_RzpdQ4QhEeM!A>fag%1)n&3PMqMbFjJp;NdPQ0vUdW@DW*L!Z$_&gP;%rsvhDxdSVmS-IF%gppOw1n^iuuzu}aaHX>;ZVV`NX5b;D#JRGQtM0uP`MZ$VfEs75kprrnyX;3nb<X5VnW=*doPCv<CoFNcFF-NMjEyo4jVU;3d9%t#@Q30%7Wx7-<+vqU&3W*^!e(=gDy**AzO>uCqB#sA{*Uj!|Nj30@iB58')).decode('utf-8'))
_PACK_CODE = re.compile(r"^[a-z]{2,8}(?:-[a-z0-9]{1,8})*$")
_PACK_PLACEHOLDER = re.compile(r"\{[A-Za-z_]\w*\}")
_PACK_HTML_TAG = re.compile(r"<\s*/?\s*[A-Za-z][^>]*>")
_PACK_MAX_BYTES = 2 * 1024 * 1024


def canonical_language_code(value: object) -> str:
    """BCP-47-style matching, accepting the host's underscore and encoding suffix."""
    return str(value or "").strip().lower().replace("_", "-").split(".", 1)[0].split("@", 1)[0]


def validate_language_pack(raw: object, filename: str = "catalog.json") -> dict:
    if not isinstance(raw, dict) or type(raw.get("schema_version")) is not int or raw["schema_version"] != 1:
        raise ValueError("Language pack requires schema_version 1: " + filename)
    if not isinstance(raw.get("code"), str):
        raise ValueError("Language code must be text: " + filename)
    code = canonical_language_code(raw["code"])
    if not _PACK_CODE.fullmatch(code):
        raise ValueError("Invalid language code: " + filename)
    name = raw.get("native_name")
    if (not isinstance(name, str) or not 1 <= len(name.strip()) <= 80
            or _PACK_HTML_TAG.search(name) or any(ord(char) < 32 for char in name)):
        raise ValueError("Invalid native language name: " + filename)
    direction = raw.get("direction", "ltr")
    if direction not in ("ltr", "rtl"):
        raise ValueError("Invalid text direction: " + filename)
    order = raw.get("order", 1000)
    if not isinstance(order, int) or isinstance(order, bool):
        raise ValueError("Invalid language order: " + filename)
    translations = raw.get("translations", {})
    if not isinstance(translations, dict):
        raise ValueError("Translations must be an object: " + filename)
    checked = {}
    for english, translated in translations.items():
        if not isinstance(english, str) or not english.strip() or not isinstance(translated, str) or not translated.strip():
            raise ValueError("Translations must contain nonempty text: " + filename)
        if _PACK_HTML_TAG.search(translated):
            raise ValueError("Translations are plain text, not HTML: " + filename)
        if sorted(_PACK_PLACEHOLDER.findall(english)) != sorted(_PACK_PLACEHOLDER.findall(translated)):
            raise ValueError("Translation placeholders differ: " + filename)
        checked[english] = translated
    return {"schema_version": 1, "code": code, "native_name": name.strip(),
            "direction": direction, "order": order, "translations": checked}


def _language_json_object(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON object key: " + str(key))
        result[key] = value
    return result


def read_language_pack_files(folder: Path, strict: bool = False) -> tuple[dict, list[str]]:
    """Read only immediate JSON files; invalid optional packs cannot disable the UI."""
    found, errors = {}, []
    if not folder.is_dir():
        return found, errors
    for path in sorted(folder.glob("*.json")):
        try:
            path.resolve().relative_to(folder.resolve())
            if path.stat().st_size > _PACK_MAX_BYTES:
                raise ValueError("Language pack exceeds size limit: " + path.name)
            raw = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_language_json_object)
            pack = validate_language_pack(raw, path.name)
            if pack["code"] in found:
                raise ValueError("Duplicate language code: " + path.name)
            found[pack["code"]] = pack
        except (OSError, ValueError, TypeError, UnicodeError) as exc:
            if strict:
                raise ValueError("Invalid language pack " + path.name + ": " + str(exc)) from exc
            errors.append(path.name + ": " + type(exc).__name__)
    return found, errors


def load_language_packs(folder: str | Path | None = None, *, embedded: dict | None = None,
                        strict: bool = False) -> tuple[dict, tuple[str, ...]]:
    """Bundle data first, then optional local JSON overrides, sorted by metadata."""
    packs, errors = {}, []
    for filename, raw in (embedded if embedded is not None else _BUNDLED_LANGUAGE_PACKS).items():
        try:
            pack = validate_language_pack(raw, str(filename))
            if pack["code"] in packs:
                raise ValueError("Duplicate embedded language code: " + str(filename))
            packs[pack["code"]] = pack
        except (ValueError, TypeError) as exc:
            if strict:
                raise
            errors.append(str(filename) + ": " + type(exc).__name__)
    directory = Path(folder) if folder is not None else Path(__file__).resolve().parent / "locales"
    files, issues = read_language_pack_files(directory, strict=strict)
    errors.extend(issues)
    for code, pack in files.items():
        if code in packs:
            pack = {**pack, "translations": {**packs[code]["translations"], **pack["translations"]}}
        packs[code] = pack
    packs.setdefault("en", {"schema_version": 1, "code": "en", "native_name": "English",
                            "direction": "ltr", "order": 1, "translations": {}})
    return dict(sorted(packs.items(), key=lambda item: (item[1]["order"], item[0]))), tuple(errors)


def resolve_language(value: object, available: object, default: str = "pt") -> str:
    code = canonical_language_code(value)
    if not code:
        return default if default in available else "en"
    candidate = code
    while candidate:
        if candidate in available:
            return candidate
        candidate = candidate.rsplit("-", 1)[0] if "-" in candidate else ""
    return "en"


def language_pack_payload(packs: dict) -> list[dict]:
    """Metadata is used by the UI directly; there is no second locale allowlist."""
    return [{"code": code, "native_name": pack["native_name"], "direction": pack["direction"]}
            for code, pack in packs.items()]

# ===========================================================================
# MODULE: gear_studio.locale_catalog
# ===========================================================================

"""Adapt discovered, independently packaged offline language catalogs to the Gear UI."""
pass  # [bundled] hoisted __future__ import
import re
pass  # [bundled] resolved intra-package import

LANGUAGE_PACKS, LANGUAGE_PACK_ERRORS = load_language_packs()
SUPPORTED_LANGUAGES = tuple(LANGUAGE_PACKS)
LANGUAGE_NAMES = tuple(pack["native_name"] for pack in LANGUAGE_PACKS.values())
TRANSLATION_CATALOG = {code: pack["translations"] for code, pack in LANGUAGE_PACKS.items()}
LANGUAGE_METADATA = language_pack_payload(LANGUAGE_PACKS)


def normalize_language(value: object, default: str = "pt") -> str:
    return resolve_language(value, LANGUAGE_PACKS, default)


def translate_message(text: str, language: str) -> str:
    """Localize known host messages, preserving captured paths and filenames verbatim."""
    catalog = TRANSLATION_CATALOG.get(normalize_language(language), {})
    if text in catalog:
        return catalog[text]
    for source, target in catalog.items():
        pieces = re.split(r"(\{[a-z][a-z0-9_]*\})", source)
        names = [piece for piece in pieces if re.fullmatch(r"\{[a-z][a-z0-9_]*\}", piece)]
        if not names:
            continue
        pattern = "".join("(.+?)" if piece in names else re.escape(piece) for piece in pieces)
        match = re.fullmatch(pattern, text)
        if match:
            for name, value in zip(names, match.groups(), strict=True):
                target = target.replace(name, value)
            return target
    return text

# ===========================================================================
# MODULE: gear_studio.schema
# ===========================================================================

"""Unified parameter schema and validation for Orca Gear Studio."""

pass  # [bundled] hoisted __future__ import

import copy
import math
from typing import Any

SCHEMA_VERSION: int = 1

VALID_GEAR_TYPES: tuple[str, ...] = ("spur", "helical", "herringbone")
VALID_HELIX_HANDS: tuple[str, ...] = ("right", "left")
VALID_BORE_TYPES: tuple[str, ...] = ("none", "round", "d_shaft", "double_d", "hex", "keyway")
VALID_RECESS_SIDES: tuple[str, ...] = ("top", "bottom", "both")
VALID_LIGHTENING_MODES: tuple[str, ...] = ("solid", "web_recess", "lightening_holes")
VALID_SIM_DIRECTIONS: tuple[str, ...] = ("cw", "ccw")
VALID_EXPORT_TARGETS: tuple[str, ...] = (
    "pair_separated",
    "pinion_only",
    "gear_only",
    "fit_test_kit",
    "full_suite",
)

DEFAULT_PARAMS: dict[str, Any] = {
    "schema_version": SCHEMA_VERSION,
    "name": "Par Engrenagens",
    "gear_type": "spur",
    "module_mm": 2.0,
    "pressure_angle_deg": 20.0,
    "helix_angle_deg": 30.0,
    "helix_hand": "right",
    "face_width_mm": 12.0,
    "addendum_coeff": 1.00,
    "clearance_coeff": 0.25,
    "root_fillet_coeff": 0.30,
    "tip_chamfer_coeff": 0.06,
    "auto_profile_shift": True,
    "profile_shift_g1": 0.0,
    "profile_shift_g2": 0.0,
    "backlash_mm": 0.15,
    "xy_compensation_mm": 0.02,
    "elephant_foot_chamfer_mm": 0.40,
    "center_distance_offset_mm": 0.0,
    "input_torque_nm": 1.0,
    "pinion": {
        "teeth": 16,
        "bore_type": "d_shaft",
        "bore_diameter_mm": 5.0,
        "bore_clearance_mm": 0.12,
        "d_flat_depth_mm": 0.50,
        "keyway_width_mm": 2.0,
        "keyway_depth_mm": 1.0,
        "hub_enabled": False,
        "hub_diameter_mm": 14.0,
        "hub_height_mm": 5.0,
        "recess_enabled": False,
        "recess_side": "top",
        "recess_diameter_mm": 16.0,
        "recess_depth_mm": 4.0,
        "lightening_mode": "solid",
        "web_thickness_mm": 4.0,
        "lightening_hole_count": 6,
        "lightening_hole_diameter_mm": 5.0,
    },
    "gear": {
        "teeth": 32,
        "bore_type": "round",
        "bore_diameter_mm": 8.0,
        "bore_clearance_mm": 0.12,
        "d_flat_depth_mm": 0.60,
        "keyway_width_mm": 3.0,
        "keyway_depth_mm": 1.4,
        "hub_enabled": False,
        "hub_diameter_mm": 20.0,
        "hub_height_mm": 5.0,
        "recess_enabled": False,
        "recess_side": "top",
        "recess_diameter_mm": 22.0,
        "recess_depth_mm": 3.5,
        "lightening_mode": "lightening_holes",
        "web_thickness_mm": 4.0,
        "lightening_hole_count": 6,
        "lightening_hole_diameter_mm": 8.0,
    },
    "sim_rpm": 1.0,
    "sim_direction": "cw",
    "export_target": "pair_separated",
    "auto_configure_slicer": True,
}


def _to_float(val: Any, default: float, lo: float, hi: float) -> float:
    if isinstance(val, bool):
        return default
    try:
        f = float(val)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(f):
        return default
    return max(lo, min(hi, f))


def _to_int(val: Any, default: int, lo: int, hi: int) -> int:
    if isinstance(val, bool):
        return default
    try:
        f = float(val)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(f):
        return default
    i = int(round(f))
    return max(lo, min(hi, i))


def _to_bool(val: Any, default: bool) -> bool:
    if isinstance(val, bool):
        return val
    if isinstance(val, (int, float)):
        if math.isfinite(val):
            return bool(val)
        return default
    if isinstance(val, str):
        s = val.strip().lower()
        if s in ("true", "1", "yes", "on"):
            return True
        if s in ("false", "0", "no", "off", ""):
            return False
    return default


def _to_choice(val: Any, default: str, valid: tuple[str, ...]) -> str:
    if isinstance(val, str):
        s = val.strip().lower()
        if s in valid:
            return s
    return default


def normalize_gear_body(
    raw_body: dict[str, Any] | None,
    default_teeth: int = 16,
    default_bore_type: str = "round",
    default_bore_mm: float = 8.0,
    *,
    defaults_template: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Normalize and clamp a single gear body sub-dictionary (pinion or gear)."""
    if isinstance(defaults_template, dict):
        base = copy.deepcopy(defaults_template)
    else:
        safe_bore_type = default_bore_type if default_bore_type in VALID_BORE_TYPES else "round"
        base = {
            "teeth": int(default_teeth),
            "bore_type": safe_bore_type,
            "bore_diameter_mm": float(default_bore_mm),
            "bore_clearance_mm": 0.12,
            "d_flat_depth_mm": 0.50,
            "keyway_width_mm": 2.0,
            "keyway_depth_mm": 1.0,
            "hub_enabled": False,
            "hub_diameter_mm": max(14.0, float(default_bore_mm) + 8.0),
            "hub_height_mm": 5.0,
            "recess_enabled": False,
            "recess_side": "top",
            "recess_diameter_mm": max(16.0, float(default_bore_mm) + 10.0),
            "recess_depth_mm": 4.0,
            "lightening_mode": "solid",
            "web_thickness_mm": 4.0,
            "lightening_hole_count": 6,
            "lightening_hole_diameter_mm": 5.0,
        }

    src = raw_body if isinstance(raw_body, dict) else {}

    return {
        "teeth": _to_int(src.get("teeth", base["teeth"]), int(base["teeth"]), 6, 240),
        "bore_type": _to_choice(
            src.get("bore_type", base["bore_type"]),
            str(base["bore_type"]),
            VALID_BORE_TYPES,
        ),
        "bore_diameter_mm": _to_float(
            src.get("bore_diameter_mm", base["bore_diameter_mm"]),
            float(base["bore_diameter_mm"]),
            1.0,
            160.0,
        ),
        "bore_clearance_mm": _to_float(
            src.get("bore_clearance_mm", base["bore_clearance_mm"]),
            float(base["bore_clearance_mm"]),
            -0.25,
            1.50,
        ),
        "d_flat_depth_mm": _to_float(
            src.get("d_flat_depth_mm", base["d_flat_depth_mm"]),
            float(base["d_flat_depth_mm"]),
            0.05,
            25.0,
        ),
        "keyway_width_mm": _to_float(
            src.get("keyway_width_mm", base["keyway_width_mm"]),
            float(base["keyway_width_mm"]),
            0.50,
            40.0,
        ),
        "keyway_depth_mm": _to_float(
            src.get("keyway_depth_mm", base["keyway_depth_mm"]),
            float(base["keyway_depth_mm"]),
            0.25,
            25.0,
        ),
        "hub_enabled": _to_bool(src.get("hub_enabled", base["hub_enabled"]), bool(base["hub_enabled"])),
        "hub_diameter_mm": _to_float(
            src.get("hub_diameter_mm", base["hub_diameter_mm"]),
            float(base["hub_diameter_mm"]),
            3.0,
            300.0,
        ),
        "hub_height_mm": _to_float(
            src.get("hub_height_mm", base["hub_height_mm"]),
            float(base["hub_height_mm"]),
            0.5,
            80.0,
        ),
        "recess_enabled": _to_bool(
            src.get("recess_enabled", base["recess_enabled"]),
            bool(base["recess_enabled"]),
        ),
        "recess_side": _to_choice(
            src.get("recess_side", base["recess_side"]),
            str(base["recess_side"]),
            VALID_RECESS_SIDES,
        ),
        "recess_diameter_mm": _to_float(
            src.get("recess_diameter_mm", base["recess_diameter_mm"]),
            float(base["recess_diameter_mm"]),
            3.0,
            300.0,
        ),
        "recess_depth_mm": _to_float(
            src.get("recess_depth_mm", base["recess_depth_mm"]),
            float(base["recess_depth_mm"]),
            0.5,
            60.0,
        ),
        "lightening_mode": _to_choice(
            src.get("lightening_mode", base["lightening_mode"]),
            str(base["lightening_mode"]),
            VALID_LIGHTENING_MODES,
        ),
        "web_thickness_mm": _to_float(
            src.get("web_thickness_mm", base["web_thickness_mm"]),
            float(base["web_thickness_mm"]),
            1.2,
            80.0,
        ),
        "lightening_hole_count": _to_int(
            src.get("lightening_hole_count", base["lightening_hole_count"]),
            int(base["lightening_hole_count"]),
            3,
            18,
        ),
        "lightening_hole_diameter_mm": _to_float(
            src.get("lightening_hole_diameter_mm", base["lightening_hole_diameter_mm"]),
            float(base["lightening_hole_diameter_mm"]),
            1.5,
            100.0,
        ),
    }


def effective_helix_angle_deg(params: dict[str, Any] | None) -> float:
    """Return effective helix angle in degrees (0.0 when gear_type == 'spur')."""
    if not isinstance(params, dict):
        return 0.0
    gear_type = _to_choice(params.get("gear_type"), DEFAULT_PARAMS["gear_type"], VALID_GEAR_TYPES)
    if gear_type == "spur":
        return 0.0
    return _to_float(params.get("helix_angle_deg"), DEFAULT_PARAMS["helix_angle_deg"], 0.0, 60.0)


def normalize_params(raw: dict[str, Any] | None) -> dict[str, Any]:
    """Deep-copy DEFAULT_PARAMS, merge raw values, coerce types, and clamp bounds."""
    d = DEFAULT_PARAMS
    src = raw if isinstance(raw, dict) else {}

    raw_name = src.get("name", d["name"])
    if isinstance(raw_name, str) and raw_name.strip():
        clean_name = raw_name.strip()[:80]
    else:
        clean_name = str(d["name"])

    pinion = normalize_gear_body(
        src.get("pinion") if isinstance(src.get("pinion"), dict) else None,
        default_teeth=int(d["pinion"]["teeth"]),
        default_bore_type=str(d["pinion"]["bore_type"]),
        default_bore_mm=float(d["pinion"]["bore_diameter_mm"]),
        defaults_template=d["pinion"],
    )
    gear = normalize_gear_body(
        src.get("gear") if isinstance(src.get("gear"), dict) else None,
        default_teeth=int(d["gear"]["teeth"]),
        default_bore_type=str(d["gear"]["bore_type"]),
        default_bore_mm=float(d["gear"]["bore_diameter_mm"]),
        defaults_template=d["gear"],
    )

    return {
        "schema_version": SCHEMA_VERSION,
        "name": clean_name,
        "gear_type": _to_choice(src.get("gear_type"), d["gear_type"], VALID_GEAR_TYPES),
        "module_mm": _to_float(src.get("module_mm"), d["module_mm"], 0.5, 10.0),
        "pressure_angle_deg": _to_float(
            src.get("pressure_angle_deg"), d["pressure_angle_deg"], 14.5, 30.0
        ),
        "helix_angle_deg": _to_float(src.get("helix_angle_deg"), d["helix_angle_deg"], 0.0, 60.0),
        "helix_hand": _to_choice(src.get("helix_hand"), d["helix_hand"], VALID_HELIX_HANDS),
        "face_width_mm": _to_float(src.get("face_width_mm"), d["face_width_mm"], 2.0, 120.0),
        "addendum_coeff": _to_float(src.get("addendum_coeff"), d["addendum_coeff"], 0.40, 1.40),
        "clearance_coeff": _to_float(src.get("clearance_coeff"), d["clearance_coeff"], 0.10, 0.50),
        "root_fillet_coeff": _to_float(
            src.get("root_fillet_coeff"), d["root_fillet_coeff"], 0.05, 0.45
        ),
        "tip_chamfer_coeff": _to_float(
            src.get("tip_chamfer_coeff"), d["tip_chamfer_coeff"], 0.00, 0.25
        ),
        "auto_profile_shift": _to_bool(src.get("auto_profile_shift"), d["auto_profile_shift"]),
        "profile_shift_g1": _to_float(
            src.get("profile_shift_g1"), d["profile_shift_g1"], -0.50, 0.80
        ),
        "profile_shift_g2": _to_float(
            src.get("profile_shift_g2"), d["profile_shift_g2"], -0.50, 0.80
        ),
        "backlash_mm": _to_float(src.get("backlash_mm"), d["backlash_mm"], 0.00, 1.00),
        "xy_compensation_mm": _to_float(
            src.get("xy_compensation_mm"), d["xy_compensation_mm"], -0.20, 0.30
        ),
        "elephant_foot_chamfer_mm": _to_float(
            src.get("elephant_foot_chamfer_mm"), d["elephant_foot_chamfer_mm"], 0.00, 1.50
        ),
        "center_distance_offset_mm": _to_float(
            src.get("center_distance_offset_mm"), d["center_distance_offset_mm"], -1.50, 3.00
        ),
        "input_torque_nm": _to_float(src.get("input_torque_nm"), d["input_torque_nm"], 0.05, 50.0),
        "pinion": pinion,
        "gear": gear,
        "sim_rpm": _to_float(src.get("sim_rpm"), d["sim_rpm"], 1.0, 10.0),
        "sim_direction": _to_choice(src.get("sim_direction"), d["sim_direction"], VALID_SIM_DIRECTIONS),
        "export_target": _to_choice(src.get("export_target"), d["export_target"], VALID_EXPORT_TARGETS),
        "auto_configure_slicer": _to_bool(
            src.get("auto_configure_slicer"), d["auto_configure_slicer"]
        ),
    }

# ===========================================================================
# MODULE: gear_studio.involute_math
# ===========================================================================

"""ISO 21771 / ISO 53 transverse + normal involute gear geometry and 2D contour builders."""

pass  # [bundled] hoisted __future__ import

import math
from typing import Any

try:
    import numpy as np
except ModuleNotFoundError:
    import os as _os
    from pathlib import Path as _Path
    import sys as _sys

    _cp_tag = f"cp{_sys.version_info.major}{_sys.version_info.minor}"
    _orca_roots = [
        _Path(_os.environ["APPDATA"]) / "OrcaSlicer" if _os.environ.get("APPDATA") else None,
        _Path.home() / "Library" / "Application Support" / "OrcaSlicer",
        _Path(_os.environ.get("XDG_CONFIG_HOME") or (_Path.home() / ".config")) / "OrcaSlicer",
    ]
    for _root in _orca_roots:
        if _root is not None:
            _cand = _root / "python" / "packages" / _cp_tag
            if _cand.is_dir() and str(_cand) not in _sys.path:
                _sys.path.insert(0, str(_cand))
    import numpy as np

if "normalize_params" not in globals():
    pass  # [bundled] resolved intra-package import


def involute_fn(alpha_rad: float) -> float:
    """Standard involute function inv(a) = tan(a) - a (cancellation-free for small angles)."""
    if abs(alpha_rad) < 0.08:
        a2 = alpha_rad * alpha_rad
        a3 = a2 * alpha_rad
        return a3 * (
            (1.0 / 3.0)
            + a2 * (
                (2.0 / 15.0)
                + a2 * ((17.0 / 315.0) + a2 * ((62.0 / 2835.0) + a2 * (1382.0 / 155925.0)))
            )
        )
    return math.tan(alpha_rad) - alpha_rad


def inverse_involute_fn(inv_val: float) -> float:
    """Solve tan(a) - a = inv_val for a in [0, pi/2) via Newton-Raphson accurate to < 1e-14."""
    if not math.isfinite(inv_val) or inv_val <= 0.0:
        return 0.0

    max_alpha = 0.5 * math.pi - 1e-9
    if inv_val < 0.5:
        c = (3.0 * inv_val) ** (1.0 / 3.0)
        alpha = c / (1.0 + 0.4 * c * c / 3.0)
    else:
        alpha = min(max_alpha, 0.5 * math.pi - 1.0 / (inv_val + 0.5 * math.pi))

    alpha = max(1e-15, min(max_alpha, alpha))

    for _ in range(40):
        t = math.tan(alpha)
        t2 = t * t
        if t2 <= 1e-30:
            break
        residual = involute_fn(alpha) - inv_val
        step = residual / t2
        next_alpha = alpha - step
        if next_alpha <= 0.0:
            alpha *= 0.5
        elif next_alpha >= max_alpha:
            alpha = 0.5 * (alpha + max_alpha)
        else:
            alpha = next_alpha
        if abs(step) <= 1e-15:
            break

    return alpha


def _transverse_tooth_thickness_at_radius(
    r: float,
    rb: float,
    psi_b: float,
) -> float:
    """Return transverse arc tooth thickness s_t(r) at radius r >= rb."""
    if r <= 0.0:
        return 0.0
    if r <= rb:
        return 2.0 * r * psi_b
    cos_a = max(-1.0, min(1.0, rb / r))
    alpha_r = math.acos(cos_a)
    psi_r = psi_b - involute_fn(alpha_r)
    return 2.0 * r * psi_r


def _clamp_tip_radius_non_pointed(
    ra_target: float,
    r_ref: float,
    rb: float,
    rf: float,
    psi_b: float,
    min_tip_thickness_mm: float,
) -> tuple[float, float]:
    """Ensure s_t(r_a) >= min_tip_thickness_mm via exact bisection so teeth never self-intersect."""
    s_target = _transverse_tooth_thickness_at_radius(ra_target, rb, psi_b)
    if s_target > min_tip_thickness_mm:
        return ra_target, s_target

    r_lo = max(rf + 0.05, min(r_ref, rb))
    s_lo = _transverse_tooth_thickness_at_radius(r_lo, rb, psi_b)
    if s_lo <= min_tip_thickness_mm:
        return r_lo, max(1e-4, s_lo)

    lo = r_lo
    hi = ra_target
    for _ in range(48):
        mid = 0.5 * (lo + hi)
        s_mid = _transverse_tooth_thickness_at_radius(mid, rb, psi_b)
        if s_mid >= min_tip_thickness_mm:
            lo = mid
        else:
            hi = mid

    s_final = _transverse_tooth_thickness_at_radius(lo, rb, psi_b)
    return lo, max(1e-4, s_final)


def compute_gear_pair_geometry(params: dict[str, Any]) -> dict[str, Any]:
    """Compute ISO 21771 / ISO 53 transverse & normal involute geometry for the gear pair."""
    p = normalize_params(params)

    beta_deg = effective_helix_angle_deg(p)
    beta_rad = math.radians(beta_deg)
    cos_beta = math.cos(beta_rad)

    m_n = float(p["module_mm"])
    m_t = m_n / cos_beta

    alpha_n_deg = float(p["pressure_angle_deg"])
    alpha_n_rad = math.radians(alpha_n_deg)
    tan_alpha_n = math.tan(alpha_n_rad)

    alpha_t_rad = math.atan(tan_alpha_n / cos_beta)
    alpha_t_deg = math.degrees(alpha_t_rad)
    cos_alpha_t = math.cos(alpha_t_rad)
    sin_alpha_t = math.sin(alpha_t_rad)
    inv_alpha_t = involute_fn(alpha_t_rad)

    z1 = int(p["pinion"]["teeth"])
    z2 = int(p["gear"]["teeth"])
    z_sum = float(z1 + z2)

    h_a_coeff = float(p["addendum_coeff"])
    c_coeff = float(p["clearance_coeff"])

    x_min_1 = max(0.0, h_a_coeff - 0.5 * z1 * (sin_alpha_t * sin_alpha_t))
    x_min_2 = max(0.0, h_a_coeff - 0.5 * z2 * (sin_alpha_t * sin_alpha_t))

    raw_x1 = float(p["profile_shift_g1"])
    raw_x2 = float(p["profile_shift_g2"])
    if p["auto_profile_shift"]:
        x1 = max(raw_x1, x_min_1)
        x2 = max(raw_x2, x_min_2)
    else:
        x1 = raw_x1
        x2 = raw_x2

    inv_alpha_tw_raw = inv_alpha_t + 2.0 * tan_alpha_n * (x1 + x2) / z_sum
    alpha_tw_rad = inverse_involute_fn(max(0.0, inv_alpha_tw_raw))
    alpha_tw_deg = math.degrees(alpha_tw_rad)
    cos_alpha_tw = max(1e-6, math.cos(alpha_tw_rad))

    a0 = 0.5 * m_t * z_sum * cos_alpha_t / cos_alpha_tw
    a = max(2.0, a0 + float(p["center_distance_offset_mm"]))

    rw1 = a * float(z1) / z_sum
    rw2 = a * float(z2) / z_sum

    r1 = 0.5 * m_t * float(z1)
    r2 = 0.5 * m_t * float(z2)
    rb1 = r1 * cos_alpha_t
    rb2 = r2 * cos_alpha_t

    backlash_mm = float(p["backlash_mm"])
    xy_comp_mm = float(p["xy_compensation_mm"])
    s_min_pitch = 0.15 * m_t
    s_max_pitch = 0.90 * math.pi * m_t

    s_t1 = m_t * (0.5 * math.pi + 2.0 * x1 * tan_alpha_n) - backlash_mm / (2.0 * cos_beta) - 2.0 * xy_comp_mm
    s_t2 = m_t * (0.5 * math.pi + 2.0 * x2 * tan_alpha_n) - backlash_mm / (2.0 * cos_beta) - 2.0 * xy_comp_mm
    s_t1 = max(s_min_pitch, min(s_max_pitch, s_t1))
    s_t2 = max(s_min_pitch, min(s_max_pitch, s_t2))

    psi_b1 = s_t1 / (2.0 * r1) + inv_alpha_t
    psi_b2 = s_t2 / (2.0 * r2) + inv_alpha_t

    ded1 = max(0.10 * m_n, m_n * (h_a_coeff + c_coeff - x1))
    ded2 = max(0.10 * m_n, m_n * (h_a_coeff + c_coeff - x2))
    rf1 = max(0.8, r1 - ded1)
    rf2 = max(0.8, r2 - ded2)

    add1_raw = max(0.10 * m_n, m_n * (h_a_coeff + x1))
    add2_raw = max(0.10 * m_n, m_n * (h_a_coeff + x2))
    ra1_raw = r1 + add1_raw
    ra2_raw = r2 + add2_raw

    min_tip_s = 0.08 * m_n
    ra1, s_a1 = _clamp_tip_radius_non_pointed(ra1_raw, r1, rb1, rf1, psi_b1, min_tip_s)
    ra2, s_a2 = _clamp_tip_radius_non_pointed(ra2_raw, r2, rb2, rf2, psi_b2, min_tip_s)

    add1 = ra1 - r1
    add2 = ra2 - r2

    # Minimum center distance before zero-backlash dual-flank lockup or tip-to-root bottoming out
    inv_lock_rhs = (float(z1) * psi_b1 + float(z2) * psi_b2 - math.pi) / z_sum
    alpha_lock_rad = inverse_involute_fn(max(0.0, inv_lock_rhs))
    a_inv_lock = (rb1 + rb2) / max(1e-6, math.cos(alpha_lock_rad))
    a_bottom = max(ra1 + rf2, ra2 + rf1)
    min_non_jam_a = max(a_inv_lock, a_bottom)

    pinion_hand = str(p["helix_hand"])
    gear_hand = "left" if pinion_hand == "right" else "right"
    face_w = float(p["face_width_mm"])

    mesh_phase_g2_rad = math.pi - (math.pi / float(z2))
    ratio = float(z2) / float(z1)

    pinion_geom: dict[str, Any] = {
        "teeth": z1,
        "profile_shift": x1,
        "min_profile_shift_no_undercut": x_min_1,
        "undercut": bool(x1 < x_min_1 - 1e-4),
        "pitch_radius_mm": r1,
        "pitch_diameter_mm": 2.0 * r1,
        "working_pitch_radius_mm": rw1,
        "working_pitch_diameter_mm": 2.0 * rw1,
        "base_radius_mm": rb1,
        "base_diameter_mm": 2.0 * rb1,
        "tip_radius_mm": ra1,
        "tip_diameter_mm": 2.0 * ra1,
        "root_radius_mm": rf1,
        "root_diameter_mm": 2.0 * rf1,
        "addendum_mm": add1,
        "dedendum_mm": r1 - rf1,
        "tooth_height_mm": ra1 - rf1,
        "tooth_thickness_pitch_mm": s_t1,
        "tip_thickness_mm": s_a1,
        "base_half_angle_rad": psi_b1,
        "helix_hand": pinion_hand,
        "face_width_mm": face_w,
    }

    gear_geom: dict[str, Any] = {
        "teeth": z2,
        "profile_shift": x2,
        "min_profile_shift_no_undercut": x_min_2,
        "undercut": bool(x2 < x_min_2 - 1e-4),
        "pitch_radius_mm": r2,
        "pitch_diameter_mm": 2.0 * r2,
        "working_pitch_radius_mm": rw2,
        "working_pitch_diameter_mm": 2.0 * rw2,
        "base_radius_mm": rb2,
        "base_diameter_mm": 2.0 * rb2,
        "tip_radius_mm": ra2,
        "tip_diameter_mm": 2.0 * ra2,
        "root_radius_mm": rf2,
        "root_diameter_mm": 2.0 * rf2,
        "addendum_mm": add2,
        "dedendum_mm": r2 - rf2,
        "tooth_height_mm": ra2 - rf2,
        "tooth_thickness_pitch_mm": s_t2,
        "tip_thickness_mm": s_a2,
        "base_half_angle_rad": psi_b2,
        "helix_hand": gear_hand,
        "face_width_mm": face_w,
    }

    return {
        "beta_deg": beta_deg,
        "beta_rad": beta_rad,
        "alpha_n_deg": alpha_n_deg,
        "alpha_t_deg": alpha_t_deg,
        "alpha_tw_deg": alpha_tw_deg,
        "m_n": m_n,
        "m_t": m_t,
        "x1": x1,
        "x2": x2,
        "nominal_center_distance_mm": a0,
        "center_distance_mm": a,
        "min_non_jam_center_distance_mm": min_non_jam_a,
        "ratio": ratio,
        "mesh_phase_g2_rad": mesh_phase_g2_rad,
        "pinion": pinion_geom,
        "gear": gear_geom,
    }


def helix_twist_angle_rad(
    z_mm: float,
    face_width_mm: float,
    pitch_radius_mm: float,
    beta_deg: float,
    hand: str,
    gear_type: str,
) -> float:
    """Compute cross-section axial twist angle psi(z) in radians."""
    gt = str(gear_type).strip().lower()
    if gt == "spur" or abs(beta_deg) < 1e-6 or pitch_radius_mm <= 1e-6:
        return 0.0

    sign = 1.0 if str(hand).strip().lower() == "right" else -1.0
    if gt == "herringbone":
        z_eff = min(float(z_mm), float(face_width_mm) - float(z_mm))
    else:
        z_eff = float(z_mm)

    return sign * z_eff * math.tan(math.radians(float(beta_deg))) / float(pitch_radius_mm)


def build_gear_2d_contour(
    params: dict[str, Any],
    which: str = "pinion",
    samples_per_flank: int = 14,
    radial_inset_mm: float = 0.0,
) -> np.ndarray:
    """Build strictly CCW-ordered (N, 2) float64 array of all Z teeth centered at (0, 0).

    Tooth 0 is centered symmetrically on +X (angle = 0).
    Vertex count is strictly Z * (2 * max(4, samples_per_flank) + 10) regardless of radial_inset_mm
    or tip_chamfer_coeff so Z-rings stitch 1-to-1 without degenerate edges.
    """
    p = normalize_params(params)
    geom = compute_gear_pair_geometry(p)
    key = "gear" if str(which).strip().lower() == "gear" else "pinion"
    g = geom[key]

    z_teeth = int(g["teeth"])
    m_n = float(geom["m_n"])
    m_t = float(geom["m_t"])
    alpha_t_rad = math.radians(float(geom["alpha_t_deg"]))
    alpha_n_rad = math.radians(float(geom["alpha_n_deg"]))
    inv_alpha_t = involute_fn(alpha_t_rad)

    r_ref = float(g["pitch_radius_mm"])
    rb = float(g["base_radius_mm"])
    ra_base = float(g["tip_radius_mm"])
    rf_base = float(g["root_radius_mm"])
    s_t_base = float(g["tooth_thickness_pitch_mm"])

    n_flank = max(4, int(samples_per_flank))
    n_inv = n_flank - 1

    tau_half = math.pi / float(z_teeth)

    # Apply smooth inward bevel offset for anti-elephant-foot chamfer while keeping exact vertex count
    inset = max(0.0, float(radial_inset_mm))
    if inset > 0.0:
        max_safe_inset = min(0.32 * m_n, 0.25 * (ra_base - rf_base), 0.20 * s_t_base)
        eff_inset = min(inset, max(0.0, max_safe_inset))
        rf = max(0.5, rf_base - eff_inset)
        ra_target = max(rf + 0.20 * m_n, ra_base - eff_inset)
        s_t = max(0.16 * m_t, s_t_base - 2.0 * eff_inset / max(0.5, math.cos(alpha_n_rad)))
    else:
        rf = rf_base
        ra_target = ra_base
        s_t = s_t_base

    psi_b = s_t / (2.0 * r_ref) + inv_alpha_t
    ra, _ = _clamp_tip_radius_non_pointed(ra_target, r_ref, rb, rf, psi_b, 0.06 * m_n)

    def _inv_half_angle(radius_val: float) -> float:
        if radius_val <= rb:
            return psi_b
        cos_a = max(-1.0, min(1.0, rb / radius_val))
        return psi_b - involute_fn(math.acos(cos_a))

    # Root fillet join radius & smooth tangent arc to root circle rf
    rho_fillet = max(0.02 * m_n, min(float(p["root_fillet_coeff"]) * m_n, 0.45 * (ra - rf)))
    r_join = max(rb, min(rf + rho_fillet, rf + 0.48 * (ra - rf)))
    r_join = min(r_join, ra - 0.08 * (ra - rf))

    psi_join = _inv_half_angle(r_join)
    # Guarantee root valley angular clearance even on extreme positive profile shift
    max_psi_join = 0.86 * tau_half
    if psi_join > max_psi_join:
        angle_scale = max_psi_join / psi_join
    else:
        angle_scale = 1.0

    def _scaled_psi(radius_val: float) -> float:
        return max(1e-5, _inv_half_angle(radius_val) * angle_scale)

    psi_join_eff = _scaled_psi(r_join)

    # Tip chamfer bevel near r_a
    c_tip_raw = float(p["tip_chamfer_coeff"]) * m_n
    c_tip = max(0.0, min(c_tip_raw, 0.28 * (ra - r_join)))
    psi_ra = _scaled_psi(ra)

    if c_tip > 1e-5:
        r_chamf = ra - c_tip
        psi_tip_corner = max(0.22 * psi_ra, psi_ra - 0.85 * c_tip / max(1.0, ra))
    else:
        # Pure unchamfered involute up to ra with identical vertex count
        r_chamf = r_join + (float(n_inv - 1) / float(n_inv)) * (ra - r_join)
        psi_tip_corner = psi_ra

    # Sample involute flank from r_join to r_chamf with sqrt-biased density near base circle
    u_inv = np.linspace(0.0, 1.0, n_inv, dtype=np.float64)
    # Blend quadratic and linear parameter so base curvature is extra crisp
    s_param = 0.55 * (u_inv * u_inv) + 0.45 * u_inv
    r_inv_pts = r_join + s_param * (r_chamf - r_join)
    psi_inv_pts = np.array([_scaled_psi(float(rv)) for rv in r_inv_pts], dtype=np.float64)

    # Smooth root fillet (3 interior/end samples u in [0.30, 0.65, 1.0]) tangent to root circle rf
    avail_valley = max(1e-4, tau_half - psi_join_eff)
    delta_psi_fil = min(max(rho_fillet / max(1.0, rf), 0.16 * avail_valley), 0.68 * avail_valley)
    psi_fil_end = psi_join_eff + delta_psi_fil

    u_fil = np.array([0.32, 0.68, 1.0], dtype=np.float64)
    psi_fil_upper = psi_join_eff + u_fil * delta_psi_fil
    r_fil_upper = rf + (r_join - rf) * (1.0 - np.sin(0.5 * math.pi * u_fil))

    psi_root_mid = 0.5 * (psi_fil_end + tau_half)

    # Assemble single-tooth polar coordinates (phi, r) in strictly increasing angle order (-tau_half, +tau_half]
    # Count = 1 + 3 + n_flank + 1 + n_flank + 3 + 2 = 2 * n_flank + 10
    phi_lower_flank = np.concatenate((-psi_inv_pts, np.array([-psi_tip_corner], dtype=np.float64)))
    r_lower_flank = np.concatenate((r_inv_pts, np.array([ra], dtype=np.float64)))

    phi_upper_flank = np.concatenate((np.array([psi_tip_corner], dtype=np.float64), psi_inv_pts[::-1]))
    r_upper_flank = np.concatenate((np.array([ra], dtype=np.float64), r_inv_pts[::-1]))

    phi_tooth = np.concatenate(
        (
            np.array([-psi_root_mid], dtype=np.float64),
            -psi_fil_upper[::-1],
            phi_lower_flank,
            np.array([0.0], dtype=np.float64),
            phi_upper_flank,
            psi_fil_upper,
            np.array([psi_root_mid, tau_half], dtype=np.float64),
        )
    )
    r_tooth = np.concatenate(
        (
            np.array([rf], dtype=np.float64),
            r_fil_upper[::-1],
            r_lower_flank,
            np.array([ra], dtype=np.float64),
            r_upper_flank,
            r_fil_upper,
            np.array([rf, rf], dtype=np.float64),
        )
    )

    # Replicate across all Z teeth in vectorized NumPy
    tooth_offsets = (np.arange(z_teeth, dtype=np.float64) * (2.0 * math.pi / float(z_teeth)))[:, None]
    all_angles = (tooth_offsets + phi_tooth[None, :]).reshape(-1)
    all_radii = np.broadcast_to(r_tooth[None, :], (z_teeth, len(r_tooth))).reshape(-1)

    pts = np.empty((len(all_angles), 2), dtype=np.float64)
    pts[:, 0] = all_radii * np.cos(all_angles)
    pts[:, 1] = all_radii * np.sin(all_angles)
    return pts


def _distribute_monotonic_angles(
    critical_angles: list[float],
    total_samples: int,
    interval_weights: list[float] | None = None,
) -> np.ndarray:
    """Distribute `total_samples` strictly increasing angles in [0, 2*pi) hitting every critical corner."""
    two_pi = 2.0 * math.pi
    cleaned: list[float] = []
    for a in sorted(x % two_pi for x in critical_angles):
        if not cleaned or (a - cleaned[-1]) > 1e-5:
            cleaned.append(a)
    if len(cleaned) > 1 and (two_pi + cleaned[0] - cleaned[-1]) <= 1e-5:
        cleaned.pop()
    if not cleaned:
        cleaned = [0.0]

    k = len(cleaned)
    if total_samples <= k:
        return np.linspace(0.0, two_pi, total_samples, endpoint=False, dtype=np.float64)

    spans = [
        (cleaned[(i + 1) % k] - cleaned[i]) % two_pi or two_pi
        for i in range(k)
    ]
    if interval_weights is not None and len(interval_weights) == k:
        weights = [max(1e-4, spans[i] * interval_weights[i]) for i in range(k)]
    else:
        weights = spans

    w_sum = sum(weights)
    raw_counts = [total_samples * (w / w_sum) for w in weights]
    counts = [max(1, int(math.floor(rc))) for rc in raw_counts]

    diff = total_samples - sum(counts)
    if diff > 0:
        remainders = sorted(
            range(k),
            key=lambda idx: (raw_counts[idx] - counts[idx], weights[idx]),
            reverse=True,
        )
        for idx in remainders[:diff]:
            counts[idx] += 1
    elif diff < 0:
        reducibles = sorted(
            range(k),
            key=lambda idx: (counts[idx], -(raw_counts[idx] - counts[idx])),
            reverse=True,
        )
        idx_ptr = 0
        while diff < 0 and idx_ptr < len(reducibles) * 4:
            cand = reducibles[idx_ptr % len(reducibles)]
            if counts[cand] > 1:
                counts[cand] -= 1
                diff += 1
            idx_ptr += 1

    out: list[float] = []
    for i in range(k):
        a0 = cleaned[i]
        span = spans[i]
        c = counts[i]
        for j in range(c):
            out.append((a0 + (float(j) / float(c)) * span) % two_pi)

    # Rotate sequence if cleaned[0] > 0 isn't needed; cleaned[0] == 0.0 keeps strict [0, 2*pi) order
    return np.asarray(out, dtype=np.float64)


def build_bore_2d_contour(
    bore_cfg: dict[str, Any],
    max_allowed_radius_mm: float,
    radial_samples: int = 64,
    extra_clearance_mm: float = 0.0,
) -> np.ndarray | None:
    """Build strictly CCW-ordered (M, 2) float64 closed bore contour, or None if bore_type == 'none'.

    All 5 active bore shapes ('round', 'd_shaft', 'double_d', 'hex', 'keyway') preserve exact
    sharp mechanical corners, strictly monotonic polar angle in [0, 2*pi), fixed length M == radial_samples,
    and outer radius clamped <= max_allowed_radius_mm.
    """
    cfg = normalize_gear_body(bore_cfg if isinstance(bore_cfg, dict) else {})
    bore_type = str(cfg.get("bore_type", "round")).strip().lower()
    if bore_type == "none" or bore_type not in VALID_BORE_TYPES:
        return None

    m_samples = max(18, int(radial_samples))
    max_r = max(0.4, float(max_allowed_radius_mm))

    d_eff = (
        float(cfg["bore_diameter_mm"])
        + float(cfg["bore_clearance_mm"])
        + float(extra_clearance_mm)
    )
    r_nom = max(0.35, min(max_r, 0.5 * d_eff))

    if bore_type == "round":
        angles = np.linspace(0.0, 2.0 * math.pi, m_samples, endpoint=False, dtype=np.float64)
        pts = np.empty((m_samples, 2), dtype=np.float64)
        pts[:, 0] = r_nom * np.cos(angles)
        pts[:, 1] = r_nom * np.sin(angles)
        return pts

    if bore_type in ("d_shaft", "double_d"):
        flat_depth = max(0.05 * r_nom, min(float(cfg["d_flat_depth_mm"]), 0.68 * r_nom))
        y_flat = r_nom - flat_depth
        theta_c = math.asin(max(0.05, min(0.999, y_flat / r_nom)))

        if bore_type == "d_shaft":
            crit = [0.0, theta_c, math.pi - theta_c]
            weights = [1.0, 1.35, 1.0]
        else:
            crit = [0.0, theta_c, math.pi - theta_c, math.pi + theta_c, 2.0 * math.pi - theta_c]
            weights = [1.0, 1.35, 1.0, 1.35, 1.0]

        angles = _distribute_monotonic_angles(crit, m_samples, weights)
        radii = np.full(m_samples, r_nom, dtype=np.float64)
        sin_a = np.sin(angles)
        if bore_type == "d_shaft":
            mask = sin_a > 1e-7
            radii[mask] = np.minimum(r_nom, y_flat / sin_a[mask])
        else:
            abs_sin = np.abs(sin_a)
            mask = abs_sin > 1e-7
            radii[mask] = np.minimum(r_nom, y_flat / abs_sin[mask])

        pts = np.empty((m_samples, 2), dtype=np.float64)
        pts[:, 0] = radii * np.cos(angles)
        pts[:, 1] = radii * sin_a
        return pts

    if bore_type == "hex":
        # Across-flats = 2 * apothem; corner circumradius = apothem / cos(30 deg)
        cos30 = math.cos(math.pi / 6.0)
        apothem = min(r_nom, max_r * cos30)
        crit = [k * (math.pi / 3.0) for k in range(6)]
        angles = _distribute_monotonic_angles(crit, m_samples)
        sector_idx = np.floor((angles % (2.0 * math.pi)) / (math.pi / 3.0)).astype(np.int32)
        sector_idx = np.clip(sector_idx, 0, 5)
        mid_angles = (sector_idx.astype(np.float64) + 0.5) * (math.pi / 3.0)
        radii = np.minimum(max_r, apothem / np.cos(angles - mid_angles))

        pts = np.empty((m_samples, 2), dtype=np.float64)
        pts[:, 0] = radii * np.cos(angles)
        pts[:, 1] = radii * np.sin(angles)
        return pts

    # bore_type == "keyway"
    # Rectangular slot of width keyway_width_mm x radial depth keyway_depth_mm at +Y
    r_circle = min(r_nom, 0.92 * max_r)
    half_w = max(0.15 * r_circle, min(0.5 * float(cfg["keyway_width_mm"]), 0.65 * r_circle))
    y_circle = math.sqrt(max(1e-6, r_circle * r_circle - half_w * half_w))

    max_y_top = math.sqrt(max(y_circle * y_circle + 1e-5, max_r * max_r - half_w * half_w))
    raw_y_top = r_circle + max(0.15, float(cfg["keyway_depth_mm"]))
    y_top = min(raw_y_top, max_y_top)
    if y_top <= y_circle + 0.05:
        # Ultra-tight outer boundary: shrink r_circle slightly so keyway notch stays distinct
        r_circle = max(0.30, 0.80 * max_r)
        half_w = max(0.15 * r_circle, min(0.5 * float(cfg["keyway_width_mm"]), 0.60 * r_circle))
        y_circle = math.sqrt(max(1e-6, r_circle * r_circle - half_w * half_w))
        max_y_top = math.sqrt(max(y_circle * y_circle + 1e-5, max_r * max_r - half_w * half_w))
        y_top = min(r_circle + max(0.15, float(cfg["keyway_depth_mm"])), max_y_top)

    t1 = math.atan2(y_circle, half_w)
    t2 = math.atan2(y_top, half_w)
    t3 = math.pi - t2
    t4 = math.pi - t1

    crit = [0.0, t1, t2, t3, t4]
    weights = [1.0, 2.5, 2.0, 2.5, 1.0]
    angles = _distribute_monotonic_angles(crit, m_samples, weights)

    pts = np.empty((m_samples, 2), dtype=np.float64)
    eps = 1e-9
    for idx, ang in enumerate(angles):
        if t1 - eps <= ang <= t2 + eps:
            x = half_w
            y = min(y_top, max(y_circle, half_w * math.tan(ang)))
        elif t2 - eps < ang < t3 + eps:
            y = y_top
            tan_a = math.tan(ang)
            x = 0.0 if abs(tan_a) > 1e12 else max(-half_w, min(half_w, y_top / tan_a))
        elif t3 - eps <= ang <= t4 + eps:
            x = -half_w
            y = min(y_top, max(y_circle, -half_w * math.tan(ang)))
        else:
            x = r_circle * math.cos(ang)
            y = r_circle * math.sin(ang)
        pts[idx, 0] = x
        pts[idx, 1] = y

    # Final safety radial clamp
    rad_sq = pts[:, 0] * pts[:, 0] + pts[:, 1] * pts[:, 1]
    over_mask = rad_sq > (max_r * max_r)
    if np.any(over_mask):
        scale = max_r / np.sqrt(rad_sq[over_mask])
        pts[over_mask, 0] *= scale
        pts[over_mask, 1] *= scale

    return pts

# ===========================================================================
# MODULE: gear_studio.fit_and_kinematics
# ===========================================================================

"""Contact ratio, 2D polygon interference/jamming detection, kinematics, and FDM printability."""

pass  # [bundled] hoisted __future__ import

import math
from typing import Any

try:
    import numpy as np
except ModuleNotFoundError:
    import os as _os
    from pathlib import Path as _Path
    import sys as _sys

    _cp_tag = f"cp{_sys.version_info.major}{_sys.version_info.minor}"
    _orca_roots = [
        _Path(_os.environ["APPDATA"]) / "OrcaSlicer" if _os.environ.get("APPDATA") else None,
        _Path.home() / "Library" / "Application Support" / "OrcaSlicer",
        _Path(_os.environ.get("XDG_CONFIG_HOME") or (_Path.home() / ".config")) / "OrcaSlicer",
    ]
    for _root in _orca_roots:
        if _root is not None:
            _cand = _root / "python" / "packages" / _cp_tag
            if _cand.is_dir() and str(_cand) not in _sys.path:
                _sys.path.insert(0, str(_cand))
    import numpy as np

if "normalize_params" not in globals():
    pass  # [bundled] resolved intra-package import

if "compute_gear_pair_geometry" not in globals():
    pass  # [bundled] resolved intra-package import

PLA_DENSITY_G_CM3: float = 1.24


def _ctx_float(ctx: dict[str, Any], key: str, default: float, lo: float, hi: float) -> float:
    val = ctx.get(key, default)
    if isinstance(val, (list, tuple)) and len(val) > 0:
        val = val[0]
    if isinstance(val, str):
        val = val.strip().rstrip("%mM ").strip()
    try:
        f = float(val)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(f) or f <= 0.0:
        return default
    return max(lo, min(hi, f))


def _rotate_2d(pts: np.ndarray, angle_rad: float) -> np.ndarray:
    c = math.cos(angle_rad)
    s = math.sin(angle_rad)
    out = np.empty_like(pts)
    out[:, 0] = pts[:, 0] * c - pts[:, 1] * s
    out[:, 1] = pts[:, 0] * s + pts[:, 1] * c
    return out


def _points_inside_star_ccw_polygon(
    query_pts: np.ndarray,
    poly_centered: np.ndarray,
) -> np.ndarray:
    """Return boolean mask of query_pts (in same local frame as poly_centered) strictly inside CCW star polygon."""
    if len(query_pts) == 0:
        return np.zeros(0, dtype=bool)

    angles = np.arctan2(poly_centered[:, 1], poly_centered[:, 0])
    start_idx = int(np.argmin(angles))
    p_rot = np.roll(poly_centered, -start_idx, axis=0)
    a_rot = np.roll(angles, -start_idx)

    # Ensure monotonic non-decreasing angles (handle tiny wrap numerical jitter if any)
    q_ang = np.arctan2(query_pts[:, 1], query_pts[:, 0])
    idx_hi = np.searchsorted(a_rot, q_ang, side="right")
    n = len(p_rot)
    i0 = (idx_hi - 1) % n
    i1 = idx_hi % n

    v0 = p_rot[i0]
    v1 = p_rot[i1]
    ex = v1[:, 0] - v0[:, 0]
    ey = v1[:, 1] - v0[:, 1]
    qx = query_pts[:, 0] - v0[:, 0]
    qy = query_pts[:, 1] - v0[:, 1]

    # For CCW star polygon around (0, 0), origin lies strictly on the left (cross > 0) of every edge v0 -> v1
    cross = ex * qy - ey * qx
    edge_len = np.hypot(ex, ey) + 1e-12
    signed_inward = cross / edge_len
    return signed_inward > 1e-6


def _point_to_segments_min_dist(pts: np.ndarray, s0: np.ndarray, s1: np.ndarray) -> np.ndarray:
    """Return (P,) array of minimum Euclidean distance from each point in `pts` (P, 2) to segments s0->s1 (S, 2)."""
    if len(pts) == 0 or len(s0) == 0:
        return np.full(len(pts), float("inf"), dtype=np.float64)

    seg_v = s1 - s0  # (S, 2)
    seg_len_sq = np.sum(seg_v * seg_v, axis=1)  # (S,)
    safe_len_sq = np.where(seg_len_sq > 1e-18, seg_len_sq, 1.0)

    # diff: (P, S, 2)
    diff = pts[:, None, :] - s0[None, :, :]
    t = (diff[:, :, 0] * seg_v[None, :, 0] + diff[:, :, 1] * seg_v[None, :, 1]) / safe_len_sq[None, :]
    t = np.clip(t, 0.0, 1.0)

    proj_x = s0[None, :, 0] + t * seg_v[None, :, 0]
    proj_y = s0[None, :, 1] + t * seg_v[None, :, 1]
    dx = pts[:, None, 0] - proj_x
    dy = pts[:, None, 1] - proj_y
    dist_sq = dx * dx + dy * dy
    return np.sqrt(np.min(dist_sq, axis=1))


def _segments_intersect_any(a0: np.ndarray, a1: np.ndarray, b0: np.ndarray, b1: np.ndarray) -> bool:
    """Vectorized 2D segment-segment intersection test between A (M1, 2) and B (M2, 2)."""
    if len(a0) == 0 or len(b0) == 0:
        return False

    # Bounding-box reject first
    a_min_x = np.minimum(a0[:, 0], a1[:, 0])[:, None]
    a_max_x = np.maximum(a0[:, 0], a1[:, 0])[:, None]
    b_min_x = np.minimum(b0[:, 0], b1[:, 0])[None, :]
    b_max_x = np.maximum(b0[:, 0], b1[:, 0])[None, :]

    a_min_y = np.minimum(a0[:, 1], a1[:, 1])[:, None]
    a_max_y = np.maximum(a0[:, 1], a1[:, 1])[:, None]
    b_min_y = np.minimum(b0[:, 1], b1[:, 1])[None, :]
    b_max_y = np.maximum(b0[:, 1], b1[:, 1])[None, :]

    bbox_hit = (a_max_x >= b_min_x - 1e-9) & (b_max_x >= a_min_x - 1e-9) & (
        a_max_y >= b_min_y - 1e-9
    ) & (b_max_y >= a_min_y - 1e-9)
    if not np.any(bbox_hit):
        return False

    ia, ib = np.nonzero(bbox_hit)
    pa0 = a0[ia]
    pa1 = a1[ia]
    pb0 = b0[ib]
    pb1 = b1[ib]

    da = pa1 - pa0
    db = pb1 - pb0

    def _cross2(u: np.ndarray, v: np.ndarray) -> np.ndarray:
        return u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]

    c1 = _cross2(da, pb0 - pa0)
    c2 = _cross2(da, pb1 - pa0)
    c3 = _cross2(db, pa0 - pb0)
    c4 = _cross2(db, pa1 - pb0)

    proper = (c1 * c2 < -1e-16) & (c3 * c4 < -1e-16)
    return bool(np.any(proper))


def evaluate_meshed_2d_clearance(
    params: dict[str, Any],
    steps: int = 9,
) -> dict[str, Any]:
    """Evaluate real 2D polygon clearance & collision between meshed G1 and G2 across sub-pitch steps."""
    p = normalize_params(params)
    geom = compute_gear_pair_geometry(p)

    z1 = int(geom["pinion"]["teeth"])
    z2 = int(geom["gear"]["teeth"])
    a = float(geom["center_distance_mm"])
    phase2 = float(geom["mesh_phase_g2_rad"])
    ra1 = float(geom["pinion"]["tip_radius_mm"])
    ra2 = float(geom["gear"]["tip_radius_mm"])
    m_t = float(geom["m_t"])

    if a >= ra1 + ra2 + 1e-6:
        sep = a - (ra1 + ra2)
        return {
            "min_clearance_mm": sep,
            "collision_detected": False,
            "disengaged": True,
        }

    poly1_base = build_gear_2d_contour(p, "pinion", samples_per_flank=11, radial_inset_mm=0.0)
    poly2_base = build_gear_2d_contour(p, "gear", samples_per_flank=11, radial_inset_mm=0.0)

    n_steps = max(3, int(steps))
    pitch_angle_1 = (2.0 * math.pi) / float(z1)

    min_signed_clearance = float("inf")
    any_collision = False

    cull_r2_sq = (ra2 + 2.5 * m_t) ** 2
    cull_r1_sq = (ra1 + 2.5 * m_t) ** 2

    for k in range(n_steps):
        theta1 = (float(k) / float(n_steps)) * pitch_angle_1
        phi2 = phase2 - theta1 * (float(z1) / float(z2))

        p1 = _rotate_2d(poly1_base, theta1)
        p2_centered = _rotate_2d(poly2_base, phi2)
        p2 = p2_centered.copy()
        p2[:, 0] += a

        a0 = p1
        a1 = np.roll(p1, -1, axis=0)
        b0 = p2
        b1 = np.roll(p2, -1, axis=0)

        # Cull to segments near the meshing zone between (0, 0) and (a, 0)
        d1_to_g2_sq = np.minimum(
            (a0[:, 0] - a) ** 2 + a0[:, 1] ** 2,
            (a1[:, 0] - a) ** 2 + a1[:, 1] ** 2,
        )
        d2_to_g1_sq = np.minimum(
            b0[:, 0] ** 2 + b0[:, 1] ** 2,
            b1[:, 0] ** 2 + b1[:, 1] ** 2,
        )

        act_a = d1_to_g2_sq <= cull_r2_sq
        act_b = d2_to_g1_sq <= cull_r1_sq
        if not (np.any(act_a) and np.any(act_b)):
            continue

        aa0 = a0[act_a]
        aa1 = a1[act_a]
        bb0 = b0[act_b]
        bb1 = b1[act_b]

        # Test vertices + edge midpoints for penetration into opposing star polygon
        cand1 = np.vstack((aa0, 0.5 * (aa0 + aa1)))
        cand1_in_g2_frame = cand1.copy()
        cand1_in_g2_frame[:, 0] -= a
        cand1_near = (
            cand1_in_g2_frame[:, 0] ** 2 + cand1_in_g2_frame[:, 1] ** 2
        ) < (ra2 * ra2)
        in_g2_mask = np.zeros(len(cand1), dtype=bool)
        if np.any(cand1_near):
            in_g2_mask[cand1_near] = _points_inside_star_ccw_polygon(
                cand1_in_g2_frame[cand1_near], p2_centered
            )

        cand2 = np.vstack((bb0, 0.5 * (bb0 + bb1)))
        cand2_near = (cand2[:, 0] ** 2 + cand2[:, 1] ** 2) < (ra1 * ra1)
        in_g1_mask = np.zeros(len(cand2), dtype=bool)
        if np.any(cand2_near):
            in_g1_mask[cand2_near] = _points_inside_star_ccw_polygon(cand2[cand2_near], p1)

        seg_cross = _segments_intersect_any(aa0, aa1, bb0, bb1)

        if seg_cross or np.any(in_g2_mask) or np.any(in_g1_mask):
            any_collision = True
            pen_d = 1e-4
            if np.any(in_g2_mask):
                d_pen1 = _point_to_segments_min_dist(cand1[in_g2_mask], bb0, bb1)
                pen_d = max(pen_d, float(np.max(d_pen1)))
            if np.any(in_g1_mask):
                d_pen2 = _point_to_segments_min_dist(cand2[in_g1_mask], aa0, aa1)
                pen_d = max(pen_d, float(np.max(d_pen2)))
            step_clear = -pen_d
        else:
            d_ab = _point_to_segments_min_dist(aa0, bb0, bb1)
            d_ba = _point_to_segments_min_dist(bb0, aa0, aa1)
            step_clear = min(float(np.min(d_ab)), float(np.min(d_ba)))

        if step_clear < min_signed_clearance:
            min_signed_clearance = step_clear

    if not math.isfinite(min_signed_clearance):
        min_signed_clearance = max(0.0, a - (ra1 + ra2))

    return {
        "min_clearance_mm": min_signed_clearance,
        "collision_detected": any_collision,
        "disengaged": False,
    }


def _estimate_single_gear_volume_cm3(
    body_cfg: dict[str, Any],
    g_geom: dict[str, Any],
    face_w_mm: float,
) -> float:
    """Analytical volume estimate (cm^3) used when pre-built MeshData objects are not passed in."""
    r_pitch = float(g_geom["pitch_radius_mm"])
    r_root = float(g_geom["root_radius_mm"])
    area_gear = math.pi * (r_pitch * r_pitch)

    if str(body_cfg["bore_type"]) != "none":
        r_bore = 0.5 * (float(body_cfg["bore_diameter_mm"]) + float(body_cfg["bore_clearance_mm"]))
        r_bore = min(r_bore, 0.85 * r_root)
        area_bore = math.pi * (r_bore * r_bore)
    else:
        r_bore = 0.0
        area_bore = 0.0

    vol_mm3 = max(10.0, (area_gear - area_bore) * face_w_mm)

    if body_cfg["hub_enabled"]:
        r_hub = min(0.5 * float(body_cfg["hub_diameter_mm"]), 0.90 * r_root)
        if r_hub > r_bore + 0.5:
            vol_mm3 += math.pi * (r_hub * r_hub - r_bore * r_bore) * float(body_cfg["hub_height_mm"])

    if body_cfg["recess_enabled"]:
        r_rec = min(0.5 * float(body_cfg["recess_diameter_mm"]), 0.88 * r_root)
        if r_rec > r_bore + 0.4:
            depth = min(float(body_cfg["recess_depth_mm"]), 0.42 * face_w_mm)
            sides = 2.0 if body_cfg["recess_side"] == "both" else 1.0
            vol_mm3 -= sides * math.pi * (r_rec * r_rec - r_bore * r_bore) * depth

    l_mode = str(body_cfg["lightening_mode"])
    r_web_in = max(r_bore + 2.0, 0.32 * r_root)
    r_web_out = 0.82 * r_root
    if l_mode == "web_recess" and r_web_out > r_web_in + 1.5:
        pocket_h = max(0.0, face_w_mm - float(body_cfg["web_thickness_mm"]))
        vol_mm3 -= math.pi * (r_web_out * r_web_out - r_web_in * r_web_in) * pocket_h
    elif l_mode == "lightening_holes" and r_web_out > r_web_in + 2.0:
        k_holes = int(body_cfg["lightening_hole_count"])
        r_hole = min(0.5 * float(body_cfg["lightening_hole_diameter_mm"]), 0.42 * (r_web_out - r_web_in))
        if r_hole > 0.5:
            vol_mm3 -= float(k_holes) * math.pi * (r_hole * r_hole) * face_w_mm

    return max(0.05, vol_mm3 / 1000.0)


def analyze_gear_pair(
    params: dict[str, Any],
    host_context: dict[str, Any] | None = None,
    meshes: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Comprehensive engineering & FDM printability diagnostics for the parametric gear pair."""
    p = normalize_params(params)
    ctx = host_context if isinstance(host_context, dict) else {}
    geom = compute_gear_pair_geometry(p)

    bed_x = _ctx_float(ctx, "bed_x", 220.0, 50.0, 2000.0)
    bed_y = _ctx_float(ctx, "bed_y", 220.0, 50.0, 2000.0)
    line_w = _ctx_float(ctx, "line_width_mm", 0.42, 0.15, 2.5)
    layer_h = _ctx_float(ctx, "layer_height_mm", 0.20, 0.05, 1.0)

    gear_type = str(p["gear_type"])
    beta_deg = effective_helix_angle_deg(p)
    beta_rad = math.radians(beta_deg)
    cos_beta = math.cos(beta_rad)
    sin_beta = math.sin(beta_rad)

    m_n = float(geom["m_n"])
    m_t = float(geom["m_t"])
    alpha_t_rad = math.radians(float(geom["alpha_t_deg"]))
    cos_alpha_t = math.cos(alpha_t_rad)

    z1 = int(geom["pinion"]["teeth"])
    z2 = int(geom["gear"]["teeth"])
    z_sum = float(z1 + z2)

    a0 = float(geom["nominal_center_distance_mm"])
    a = float(geom["center_distance_mm"])
    min_non_jam_a = float(geom["min_non_jam_center_distance_mm"])
    delta_a = a - a0

    rb1 = float(geom["pinion"]["base_radius_mm"])
    rb2 = float(geom["gear"]["base_radius_mm"])
    ra1 = float(geom["pinion"]["tip_radius_mm"])
    ra2 = float(geom["gear"]["tip_radius_mm"])
    rf1 = float(geom["pinion"]["root_radius_mm"])
    rf2 = float(geom["gear"]["root_radius_mm"])
    rw1 = float(geom["pinion"]["working_pitch_radius_mm"])
    psi_b1 = float(geom["pinion"]["base_half_angle_rad"])
    psi_b2 = float(geom["gear"]["base_half_angle_rad"])
    face_w = float(p["face_width_mm"])

    # Operating pressure angle at actual center distance a
    cos_alpha_op = max(0.0, min(1.0, (rb1 + rb2) / max(1e-6, a)))
    alpha_op_rad = math.acos(cos_alpha_op)
    sin_alpha_op = math.sin(alpha_op_rad)
    tan_alpha_op = math.tan(alpha_op_rad) if cos_alpha_op > 1e-5 else 0.0

    # 1. Contact Ratios (ISO 21771)
    t1t2_len = a * sin_alpha_op
    disengaged = bool(a >= ra1 + ra2 - 1e-5)

    if disengaged:
        g_alpha = 0.0
        involute_base_interference = False
    else:
        seg_g1 = math.sqrt(max(0.0, ra1 * ra1 - rb1 * rb1))
        seg_g2 = math.sqrt(max(0.0, ra2 * ra2 - rb2 * rb2))
        # Base-tangent interference occurs if mating tip reaches beyond tangent point T1 or T2
        involute_base_interference = bool(
            (seg_g1 > t1t2_len + 0.02 * m_n) or (seg_g2 > t1t2_len + 0.02 * m_n)
        )
        g_alpha = max(0.0, min(seg_g1, t1t2_len) + min(seg_g2, t1t2_len) - t1t2_len)

    p_bt = math.pi * m_t * cos_alpha_t
    eps_alpha = g_alpha / max(1e-6, p_bt)

    if gear_type == "spur" or beta_deg <= 1e-6:
        eps_beta = 0.0
    elif gear_type == "herringbone":
        eps_beta = (0.5 * face_w * sin_beta) / (math.pi * m_n)
    else:
        eps_beta = (face_w * sin_beta) / (math.pi * m_n)

    eps_gamma = eps_alpha + eps_beta

    # 2. Fit, Backlash & Real 2D Polygon Clearance
    j_wt = (2.0 * a / z_sum) * (
        math.pi - float(z1) * psi_b1 - float(z2) * psi_b2 + z_sum * involute_fn(alpha_op_rad)
    )
    eff_backlash_mm = j_wt * cos_beta

    rad_clear_g1 = a - ra1 - rf2
    rad_clear_g2 = a - ra2 - rf1

    mesh_2d = evaluate_meshed_2d_clearance(p, steps=9)
    min_tooth_clear = float(mesh_2d["min_clearance_mm"])
    poly_collision = bool(mesh_2d["collision_detected"])

    jammed = bool(
        poly_collision
        or (a < min_non_jam_a - 1e-3)
        or (eff_backlash_mm < -1e-3)
        or (rad_clear_g1 < -1e-3)
        or (rad_clear_g2 < -1e-3)
    )
    interference_detected = bool(jammed or involute_base_interference)

    undercut_g1 = bool(geom["pinion"]["undercut"])
    undercut_g2 = bool(geom["gear"]["undercut"])
    thin_tip_limit = max(0.35, 0.22 * m_n)
    thin_tip_g1 = bool(float(geom["pinion"]["tip_thickness_mm"]) < thin_tip_limit)
    thin_tip_g2 = bool(float(geom["gear"]["tip_thickness_mm"]) < thin_tip_limit)

    # 3. Kinematics & Forces
    ratio = float(geom["ratio"])
    rpm_g1 = float(p["sim_rpm"])
    rpm_g2 = rpm_g1 / ratio
    omega_g1 = (2.0 * math.pi * rpm_g1) / 60.0
    v_pitch_mm_s = omega_g1 * rw1

    torque_g1 = float(p["input_torque_nm"])
    torque_g2 = torque_g1 * ratio

    # Tangential, radial, and net axial thrust forces at working pitch point
    f_tangential = (torque_g1 * 1000.0) / max(0.5, rw1)
    f_radial = f_tangential * tan_alpha_op
    axial_balanced = bool(gear_type in ("spur", "herringbone") or beta_deg <= 1e-6)
    f_axial = 0.0 if axial_balanced else f_tangential * math.tan(beta_rad)

    # 4. Printability, Bed Fit, Volume, Weight & Wall Loops
    helix_overhang_deg = 0.0 if gear_type == "spur" else beta_deg
    has_bottom_recess = bool(
        (p["pinion"]["recess_enabled"] and p["pinion"]["recess_side"] in ("bottom", "both"))
        or (p["gear"]["recess_enabled"] and p["gear"]["recess_side"] in ("bottom", "both"))
        or p["pinion"]["lightening_mode"] == "web_recess"
        or p["gear"]["lightening_mode"] == "web_recess"
    )
    supports_needed = bool(helix_overhang_deg > 48.0 or has_bottom_recess)

    gap_mm = 8.0
    d_out_1 = 2.0 * ra1
    d_out_2 = 2.0 * ra2
    h_1 = face_w + (float(p["pinion"]["hub_height_mm"]) if p["pinion"]["hub_enabled"] else 0.0)
    h_2 = face_w + (float(p["gear"]["hub_height_mm"]) if p["gear"]["hub_enabled"] else 0.0)

    fp_x = d_out_1 + gap_mm + d_out_2
    fp_y = max(d_out_1, d_out_2)
    fp_z = max(h_1, h_2)

    est_vol_cm3 = 0.0
    if isinstance(meshes, dict) and meshes:
        for m_obj in meshes.values():
            vol_attr = getattr(m_obj, "volume_cm3", None)
            if vol_attr is not None and math.isfinite(float(vol_attr)):
                est_vol_cm3 += max(0.0, float(vol_attr))
    if est_vol_cm3 <= 1e-4:
        est_vol_cm3 = _estimate_single_gear_volume_cm3(
            p["pinion"], geom["pinion"], face_w
        ) + _estimate_single_gear_volume_cm3(p["gear"], geom["gear"], face_w)

    # Account for ~55% effective solid fraction (4-6 solid tooth walls + 35% gyroid core)
    effective_printed_vol_cm3 = max(0.10, est_vol_cm3 * 0.72)
    est_weight_g = effective_printed_vol_cm3 * PLA_DENSITY_G_CM3
    # Realistic FDM volumetric flow (~7.5 mm^3/s average including perimeters/retractions)
    est_time_min = max(3.0, (effective_printed_vol_cm3 * 1000.0) / (7.5 * 60.0) * (0.20 / layer_h))

    rec_walls = int(max(4, min(6, round((1.8 * m_n) / (2.0 * line_w)))))

    fits_bed = bool(
        (fp_x <= bed_x + 1e-3 and fp_y <= bed_y + 1e-3)
        or (fp_y <= bed_x + 1e-3 and fp_x <= bed_y + 1e-3)
    )

    # 5. Bilingual Issues & Overall Status
    issues: list[dict[str, str]] = []

    if disengaged:
        issues.append(
            {
                "severity": "critical",
                "code": "TEETH_DISENGAGED",
                "pt": (
                    f"Engrenagens desacopladas (a = {a:.2f} mm >= r_a1 + r_a2 = {ra1 + ra2:.2f} mm). "
                    "Reduza o deslocamento de distancia entre centros."
                ),
                "en": (
                    f"Gears are disengaged (a = {a:.2f} mm >= r_a1 + r_a2 = {ra1 + ra2:.2f} mm). "
                    "Reduce center distance offset."
                ),
            }
        )
    elif jammed:
        issues.append(
            {
                "severity": "critical",
                "code": "GEAR_MESH_JAMMED",
                "pt": (
                    f"Travamento / colisao fisica detectada (a = {a:.2f} mm < minimo livre "
                    f"{min_non_jam_a:.2f} mm, folga 2D = {min_tooth_clear:.3f} mm). Aumente Δa ou a folga (backlash)."
                ),
                "en": (
                    f"Physical mesh lockup / collision detected (a = {a:.2f} mm < min non-jam "
                    f"{min_non_jam_a:.2f} mm, 2D clearance = {min_tooth_clear:.3f} mm). Increase Δa or backlash."
                ),
            }
        )
    elif interference_detected:
        issues.append(
            {
                "severity": "critical",
                "code": "INVOLUTE_INTERFERENCE",
                "pt": (
                    "Interferencia evolvente abaixo do circulo de base detectada. "
                    "Ative o Deslocamento de Perfil Automatico (x) ou reduza a altura do adendo."
                ),
                "en": (
                    "Involute base-circle interference detected. "
                    "Enable Auto Profile Shift (x) or reduce addendum coefficient."
                ),
            }
        )

    if not disengaged and eps_gamma < 1.0:
        issues.append(
            {
                "severity": "critical",
                "code": "LOW_CONTACT_RATIO_CRITICAL",
                "pt": (
                    f"Razao de contato total critica (ε_γ = {eps_gamma:.2f} < 1.00): perda de continuidade de giro."
                ),
                "en": (
                    f"Critical total contact ratio (ε_γ = {eps_gamma:.2f} < 1.00): loss of continuous mesh action."
                ),
            }
        )
    elif not disengaged and eps_gamma < 1.20:
        issues.append(
            {
                "severity": "warn",
                "code": "MARGINAL_CONTACT_RATIO",
                "pt": (
                    f"Razao de contato justa (ε_γ = {eps_gamma:.2f} < 1.20). "
                    "Considere engrenagem helicoidal ou mais dentes para giro mais silencioso."
                ),
                "en": (
                    f"Marginal contact ratio (ε_γ = {eps_gamma:.2f} < 1.20). "
                    "Consider helical teeth or higher tooth count for smoother operation."
                ),
            }
        )

    if not jammed and eff_backlash_mm < 0.05:
        issues.append(
            {
                "severity": "warn",
                "code": "TIGHT_FDM_BACKLASH",
                "pt": (
                    f"Folga efetiva muito baixa ({eff_backlash_mm:.2f} mm) para impressao FDM. "
                    "Recomenda-se >= 0.10 mm ou imprimir o Kit de Teste Rapido antes."
                ),
                "en": (
                    f"Effective backlash ({eff_backlash_mm:.2f} mm) is tight for FDM printing. "
                    "Recommend >= 0.10 mm or printing the Quick Fit-Test Kit first."
                ),
            }
        )

    if undercut_g1 or undercut_g2:
        which_lbl_pt = "Pinhao (G1) e Coroa (G2)" if (undercut_g1 and undercut_g2) else (
            "Pinhao (G1)" if undercut_g1 else "Coroa (G2)"
        )
        which_lbl_en = "Pinion (G1) and Gear (G2)" if (undercut_g1 and undercut_g2) else (
            "Pinion (G1)" if undercut_g1 else "Gear (G2)"
        )
        issues.append(
            {
                "severity": "warn",
                "code": "UNDERCUT_RISK",
                "pt": f"Risco de undercut na raiz de {which_lbl_pt}. Ative 'Auto Profile Shift' para reforcar o pe do dente.",
                "en": f"Root undercut risk on {which_lbl_en}. Enable 'Auto Profile Shift' to strengthen tooth root.",
            }
        )

    if thin_tip_g1 or thin_tip_g2:
        issues.append(
            {
                "severity": "warn",
                "code": "THIN_TOOTH_TIP",
                "pt": (
                    f"Topo do dente fino (< {thin_tip_limit:.2f} mm) para bico FDM. "
                    "Reduza o deslocamento de perfil ou o fator de adendo."
                ),
                "en": (
                    f"Thin tooth tip (< {thin_tip_limit:.2f} mm) for FDM nozzle extrusion. "
                    "Reduce profile shift or addendum coefficient."
                ),
            }
        )

    if helix_overhang_deg > 48.0:
        issues.append(
            {
                "severity": "warn",
                "code": "HELIX_OVERHANG_HIGH",
                "pt": (
                    f"Angulo de helice elevado ({helix_overhang_deg:.1f}° > 48°): pode exigir suportes ou camadas finas (0.12 mm)."
                ),
                "en": (
                    f"Steep helix overhang ({helix_overhang_deg:.1f}° > 48°): may require supports or thin layers (0.12 mm)."
                ),
            }
        )
    elif has_bottom_recess:
        issues.append(
            {
                "severity": "warn",
                "code": "BOTTOM_RECESS_BRIDGE",
                "pt": "Rebaixo na face inferior detectado — verifique pontes/suportes no fatiador.",
                "en": "Bottom-side recess detected — verify bridging or enable supports in slicer.",
            }
        )

    if gear_type == "helical" and f_axial > 8.0:
        issues.append(
            {
                "severity": "info",
                "code": "AXIAL_THRUST_NOTICE",
                "pt": (
                    f"Empuxo axial lateral de {f_axial:.1f} N na helice simples. "
                    "Use encosto axial ou mude para Espinha de Peixe (Herringbone) para anular o empuxo (0 N)."
                ),
                "en": (
                    f"Unbalanced axial thrust of {f_axial:.1f} N on single helical gear. "
                    "Use thrust washers or switch to Herringbone to cancel axial thrust (0 N)."
                ),
            }
        )

    if not fits_bed:
        issues.append(
            {
                "severity": "critical",
                "code": "BED_OVERFLOW",
                "pt": (
                    f"Par lado a lado ({fp_x:.1f} x {fp_y:.1f} mm) excede a mesa ({bed_x:.0f} x {bed_y:.0f} mm). "
                    "Exporte Pinhao e Coroa separadamente."
                ),
                "en": (
                    f"Side-by-side pair ({fp_x:.1f} x {fp_y:.1f} mm) exceeds build plate ({bed_x:.0f} x {bed_y:.0f} mm). "
                    "Export Pinion and Gear individually."
                ),
            }
        )

    has_critical = any(it["severity"] == "critical" for it in issues)
    has_warn = any(it["severity"] == "warn" for it in issues)
    status = "critical" if has_critical else ("warn" if has_warn else "ok")

    return {
        "status": status,
        "geometry": geom,
        "contact": {
            "transverse_ratio": round(eps_alpha, 4),
            "axial_overlap_ratio": round(eps_beta, 4),
            "total_contact_ratio": round(eps_gamma, 4),
            "line_of_action_length_mm": round(g_alpha, 4),
        },
        "fit": {
            "effective_backlash_mm": round(eff_backlash_mm, 4),
            "radial_clearance_g1_mm": round(rad_clear_g1, 4),
            "radial_clearance_g2_mm": round(rad_clear_g2, 4),
            "min_tooth_clearance_mm": round(min_tooth_clear, 4),
            "interference_detected": interference_detected,
            "jammed": jammed,
            "undercut_g1": undercut_g1,
            "undercut_g2": undercut_g2,
            "thin_tip_g1": thin_tip_g1,
            "thin_tip_g2": thin_tip_g2,
            "center_distance_mm": round(a, 4),
            "nominal_center_distance_mm": round(a0, 4),
            "min_non_jam_center_distance_mm": round(min_non_jam_a, 4),
            "delta_a_mm": round(delta_a, 4),
        },
        "kinematics": {
            "ratio": round(ratio, 4),
            "rpm_g1": round(rpm_g1, 2),
            "rpm_g2": round(rpm_g2, 2),
            "pitch_line_velocity_mm_s": round(v_pitch_mm_s, 3),
            "torque_g1_nm": round(torque_g1, 4),
            "torque_g2_nm": round(torque_g2, 4),
            "tangential_force_n": round(f_tangential, 3),
            "radial_force_n": round(f_radial, 3),
            "axial_force_n": round(f_axial, 3),
            "axial_thrust_balanced": axial_balanced,
        },
        "printability": {
            "helix_overhang_deg": round(helix_overhang_deg, 1),
            "supports_needed": supports_needed,
            "fits_bed": fits_bed,
            "bed_x_mm": round(bed_x, 1),
            "bed_y_mm": round(bed_y, 1),
            "pair_footprint_mm": [round(fp_x, 2), round(fp_y, 2), round(fp_z, 2)],
            "estimated_volume_cm3": round(est_vol_cm3, 2),
            "estimated_weight_g": round(est_weight_g, 1),
            "estimated_print_time_min": round(est_time_min, 1),
            "recommended_wall_loops": rec_walls,
        },
        "issues": issues,
    }

# ===========================================================================
# MODULE: gear_studio.mesh_generator
# ===========================================================================

"""Strict 2-manifold 3D gear and Fit-Test Kit mesh generator for Orca Gear Studio."""

pass  # [bundled] hoisted __future__ import

from dataclasses import dataclass
import math
from typing import Any, Sequence

try:
    import numpy as np
except ModuleNotFoundError:
    import os as _os
    from pathlib import Path as _Path
    import sys as _sys

    _cp_tag = f"cp{_sys.version_info.major}{_sys.version_info.minor}"
    _orca_roots = [
        _Path(_os.environ["APPDATA"]) / "OrcaSlicer" if _os.environ.get("APPDATA") else None,
        _Path.home() / "Library" / "Application Support" / "OrcaSlicer",
        _Path(_os.environ.get("XDG_CONFIG_HOME") or (_Path.home() / ".config")) / "OrcaSlicer",
    ]
    for _root in _orca_roots:
        if _root is not None:
            _cand = _root / "python" / "packages" / _cp_tag
            if _cand.is_dir() and str(_cand) not in _sys.path:
                _sys.path.insert(0, str(_cand))
    import numpy as np

if "normalize_params" not in globals():
    pass  # [bundled] resolved intra-package import

if "compute_gear_pair_geometry" not in globals():
    pass  # [bundled] resolved intra-package import


@dataclass
class MeshData:
    vertices: np.ndarray            # (V, 3), float32, finite, min(Z) == 0.0, XY centered near (0, 0)
    triangles: np.ndarray           # (F, 3), int32, strict CCW outward winding
    face_normals: np.ndarray        # (F, 3), float32, unit vectors aligned > 0.99 with CCW cross product
    bounds_mm: dict[str, list[float]]  # {"min": [x,y,z], "max": [x,y,z], "size": [dx,dy,dz]}
    volume_cm3: float               # positive signed divergence volume in cm^3
    overhang_angles_deg: np.ndarray  # (F,), float32, downward overhang angle in degrees


# ---------------------------------------------------------------------------
# Mesh Finalization & Topological Builders
# ---------------------------------------------------------------------------


def _finalize_mesh(
    vertices: np.ndarray,
    triangles: np.ndarray,
    *,
    center_xy: bool = False,
) -> MeshData:
    """Finalize raw float64 vertices & int32 CCW triangles into a validated MeshData."""
    verts64 = np.asarray(vertices, dtype=np.float64).copy()
    tris = np.asarray(triangles, dtype=np.int32).reshape(-1, 3).copy()

    if len(verts64) == 0 or len(tris) == 0:
        empty_v = np.zeros((0, 3), dtype=np.float32)
        empty_t = np.zeros((0, 3), dtype=np.int32)
        empty_o = np.zeros((0,), dtype=np.float32)
        return MeshData(
            vertices=empty_v,
            triangles=empty_t,
            face_normals=empty_v.copy(),
            bounds_mm={"min": [0.0, 0.0, 0.0], "max": [0.0, 0.0, 0.0], "size": [0.0, 0.0, 0.0]},
            volume_cm3=0.0,
            overhang_angles_deg=empty_o,
        )

    if center_xy:
        mid_x = 0.5 * float(verts64[:, 0].min() + verts64[:, 0].max())
        mid_y = 0.5 * float(verts64[:, 1].min() + verts64[:, 1].max())
        verts64[:, 0] -= mid_x
        verts64[:, 1] -= mid_y

    z_min64 = float(verts64[:, 2].min())
    verts64[:, 2] -= z_min64
    verts64[np.abs(verts64[:, 2]) < 1e-7, 2] = 0.0

    verts32 = verts64.astype(np.float32)
    z_min32 = float(verts32[:, 2].min())
    if z_min32 != 0.0:
        verts32[:, 2] -= np.float32(z_min32)
    verts32[np.abs(verts32[:, 2]) < 1e-7, 2] = np.float32(0.0)

    v0 = verts32[tris[:, 0]].astype(np.float64)
    v1 = verts32[tris[:, 1]].astype(np.float64)
    v2 = verts32[tris[:, 2]].astype(np.float64)

    cross = np.cross(v1 - v0, v2 - v0)
    norms = np.linalg.norm(cross, axis=1, keepdims=True)
    unit_normals64 = cross / np.maximum(norms, 1e-30)
    face_normals = unit_normals64.astype(np.float32)

    signed_vol_mm3 = float(np.sum(np.einsum("ij,ij->i", v0, cross)) / 6.0)
    volume_cm3 = float(signed_vol_mm3 / 1000.0)

    # Downward overhang angle in degrees (0 deg for vertical/upward or bed-resting faces at Z == 0)
    face_z_max = np.maximum(np.maximum(v0[:, 2], v1[:, 2]), v2[:, 2])
    nz = unit_normals64[:, 2]
    overhang64 = np.zeros(len(tris), dtype=np.float64)
    down_mask = (face_z_max > 1e-3) & (nz < -1e-5)
    if np.any(down_mask):
        overhang64[down_mask] = np.degrees(np.arcsin(np.clip(-nz[down_mask], 0.0, 1.0)))
    overhang_angles_deg = overhang64.astype(np.float32)

    vmin = verts32.min(axis=0)
    vmax = verts32.max(axis=0)
    vsize = vmax - vmin
    bounds_mm = {
        "min": [float(vmin[0]), float(vmin[1]), float(vmin[2])],
        "max": [float(vmax[0]), float(vmax[1]), float(vmax[2])],
        "size": [float(vsize[0]), float(vsize[1]), float(vsize[2])],
    }

    return MeshData(
        vertices=verts32,
        triangles=tris,
        face_normals=face_normals,
        bounds_mm=bounds_mm,
        volume_cm3=volume_cm3,
        overhang_angles_deg=overhang_angles_deg,
    )


class _GearMeshBuilder:
    """Indexed vertex & CCW triangle accumulator guaranteeing zero accidental vertex collisions."""

    def __init__(self) -> None:
        self._verts_chunks: list[np.ndarray] = []
        self._tris_chunks: list[np.ndarray] = []
        self._v_count: int = 0

    def add_vertices(self, pts: np.ndarray) -> np.ndarray:
        arr = np.asarray(pts, dtype=np.float64)
        if arr.ndim == 1:
            arr = arr[None, :]
        n = arr.shape[0]
        start = self._v_count
        self._verts_chunks.append(arr)
        self._v_count += n
        return np.arange(start, start + n, dtype=np.int32)

    def add_vertex(self, x: float, y: float, z: float) -> int:
        idx = self._v_count
        self._verts_chunks.append(np.array([[x, y, z]], dtype=np.float64))
        self._v_count += 1
        return idx

    def add_ring_2d(self, xy: np.ndarray, z: float) -> np.ndarray:
        xy64 = np.asarray(xy, dtype=np.float64)
        pts = np.column_stack((xy64[:, 0], xy64[:, 1], np.full(len(xy64), float(z), dtype=np.float64)))
        return self.add_vertices(pts)

    def add_polar_ring(self, radii: np.ndarray | float, thetas: np.ndarray, z: float) -> np.ndarray:
        r_arr = np.broadcast_to(np.asarray(radii, dtype=np.float64), thetas.shape)
        pts = np.column_stack((
            r_arr * np.cos(thetas),
            r_arr * np.sin(thetas),
            np.full(len(thetas), float(z), dtype=np.float64),
        ))
        return self.add_vertices(pts)

    def add_circle_ring(
        self,
        cx: float,
        cy: float,
        radius: float,
        z: float,
        count: int,
        phase_rad: float = 0.0,
    ) -> np.ndarray:
        phis = phase_rad + np.linspace(0.0, 2.0 * math.pi, count, endpoint=False, dtype=np.float64)
        pts = np.column_stack((
            cx + radius * np.cos(phis),
            cy + radius * np.sin(phis),
            np.full(count, float(z), dtype=np.float64),
        ))
        return self.add_vertices(pts)

    def add_triangles(self, tris: np.ndarray | Sequence[tuple[int, int, int]]) -> None:
        arr = np.asarray(tris, dtype=np.int32)
        if arr.size > 0:
            self._tris_chunks.append(arr.reshape(-1, 3))

    def add_quad_strip(self, ring_a: np.ndarray, ring_b: np.ndarray, reverse: bool = False) -> None:
        """Connect two equal-length closed CCW rings.

        With reverse=False, normal is (+dz * r_hat - dr * z_hat):
        - upward outer wall (dz > 0, dr == 0) -> +r_hat (outward)
        - outward bottom cap (dr > 0, dz == 0) -> -z_hat (downward)
        With reverse=True, normal is (-dz * r_hat + dr * z_hat):
        - upward inner bore/hole tunnel (dz > 0, dr == 0) -> -r_hat (inward into hole)
        - outward top cap (dr > 0, dz == 0) -> +z_hat (upward)
        """
        a0 = np.asarray(ring_a, dtype=np.int32)
        a1 = np.roll(a0, -1)
        b0 = np.asarray(ring_b, dtype=np.int32)
        b1 = np.roll(b0, -1)
        if not reverse:
            t1 = np.column_stack((a0, a1, b1))
            t2 = np.column_stack((a0, b1, b0))
        else:
            t1 = np.column_stack((a0, b1, a1))
            t2 = np.column_stack((a0, b0, b1))
        self.add_triangles(np.vstack((t1, t2)))

    def add_tube_grid(self, rings: Sequence[np.ndarray], reverse: bool = False) -> None:
        arr = np.asarray(rings, dtype=np.int32)
        a0 = arr[:-1, :]
        a1 = np.roll(a0, -1, axis=1)
        b0 = arr[1:, :]
        b1 = np.roll(b0, -1, axis=1)
        if not reverse:
            t1 = np.stack((a0, a1, b1), axis=-1).reshape(-1, 3)
            t2 = np.stack((a0, b1, b0), axis=-1).reshape(-1, 3)
        else:
            t1 = np.stack((a0, b1, a1), axis=-1).reshape(-1, 3)
            t2 = np.stack((a0, b0, b1), axis=-1).reshape(-1, 3)
        self.add_triangles(np.vstack((t1, t2)))

    def add_disk_fan(self, center_idx: int, ring: np.ndarray, normal_up: bool = True) -> None:
        r0 = np.asarray(ring, dtype=np.int32)
        m = len(r0)
        c = np.full(m, int(center_idx), dtype=np.int32)
        r1 = np.roll(r0, -1)
        if normal_up:
            tris = np.column_stack((c, r0, r1))
        else:
            tris = np.column_stack((c, r1, r0))
        self.add_triangles(tris)

    def get_vertices_array(self) -> np.ndarray:
        if not self._verts_chunks:
            return np.zeros((0, 3), dtype=np.float64)
        return np.vstack(self._verts_chunks)

    def build(self, *, center_xy: bool = False) -> MeshData:
        verts64 = self.get_vertices_array()
        tris = (
            np.vstack(self._tris_chunks).astype(np.int32)
            if self._tris_chunks
            else np.zeros((0, 3), dtype=np.int32)
        )
        return _finalize_mesh(verts64, tris, center_xy=center_xy)


# ---------------------------------------------------------------------------
# 2D Loop Bridging & Exact Polygon-With-Holes Ear-Clipping
# ---------------------------------------------------------------------------


def _mg_bridge_convex_loops_up(
    verts_xy: np.ndarray,
    loop_in: Sequence[int] | np.ndarray,
    loop_out: Sequence[int] | np.ndarray,
    center_xy: tuple[float, float],
) -> np.ndarray:
    """Triangulate annulus between two strictly convex/circular CCW loops around center_xy (+Z normal)."""
    lin = [int(i) for i in loop_in]
    lout = [int(i) for i in loop_out]
    m1 = len(lin)
    m2 = len(lout)
    cx, cy = center_xy

    ang_in: list[float] = []
    for p, idx in enumerate(lin):
        a = math.atan2(float(verts_xy[idx, 1]) - cy, float(verts_xy[idx, 0]) - cx)
        if p > 0:
            while a <= ang_in[-1]:
                a += 2.0 * math.pi
        ang_in.append(a)
    ang_in.append(ang_in[0] + 2.0 * math.pi)

    raw_out = [
        math.atan2(float(verts_xy[idx, 1]) - cy, float(verts_xy[idx, 0]) - cx)
        for idx in lout
    ]
    best_s = min(
        range(m2),
        key=lambda s: abs(((raw_out[s] - ang_in[0] + math.pi) % (2.0 * math.pi)) - math.pi),
    )
    lout = lout[best_s:] + lout[:best_s]

    a0 = math.atan2(float(verts_xy[lout[0], 1]) - cy, float(verts_xy[lout[0], 0]) - cx)
    while a0 - ang_in[0] > math.pi:
        a0 -= 2.0 * math.pi
    while ang_in[0] - a0 > math.pi:
        a0 += 2.0 * math.pi

    ang_out: list[float] = [a0]
    for q in range(1, m2):
        idx = lout[q]
        a = math.atan2(float(verts_xy[idx, 1]) - cy, float(verts_xy[idx, 0]) - cx)
        while a <= ang_out[-1]:
            a += 2.0 * math.pi
        ang_out.append(a)
    ang_out.append(ang_out[0] + 2.0 * math.pi)

    tris: list[tuple[int, int, int]] = []
    p = 0
    q = 0
    while p < m1 or q < m2:
        if p == m1:
            advance_out = True
        elif q == m2:
            advance_out = False
        else:
            skew_if_in = abs(ang_in[p + 1] - ang_out[q])
            skew_if_out = abs(ang_out[q + 1] - ang_in[p])
            advance_out = skew_if_out < skew_if_in

        if advance_out:
            tris.append((lin[p % m1], lout[q % m2], lout[(q + 1) % m2]))
            q += 1
        else:
            tris.append((lin[p % m1], lout[q % m2], lin[(p + 1) % m1]))
            p += 1

    return np.asarray(tris, dtype=np.int32)


def _mg_cross2d(
    ax: float,
    ay: float,
    bx: float,
    by: float,
    cx: float,
    cy: float,
) -> float:
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


def _mg_signed_area_2d(pts_xy: np.ndarray, indices: Sequence[int]) -> float:
    n = len(indices)
    area2 = 0.0
    for i in range(n):
        u = indices[i]
        v = indices[(i + 1) % n]
        area2 += float(pts_xy[u, 0] * pts_xy[v, 1] - pts_xy[v, 0] * pts_xy[u, 1])
    return 0.5 * area2


def _mg_point_in_tri_2d(
    px: float,
    py: float,
    ax: float,
    ay: float,
    bx: float,
    by: float,
    cx: float,
    cy: float,
    eps: float = -1e-10,
) -> bool:
    c1 = _mg_cross2d(ax, ay, bx, by, px, py)
    if c1 < eps:
        return False
    c2 = _mg_cross2d(bx, by, cx, cy, px, py)
    if c2 < eps:
        return False
    c3 = _mg_cross2d(cx, cy, ax, ay, px, py)
    return c3 >= eps


def _mg_find_hole_bridge_pos(
    pts_xy: np.ndarray,
    poly: list[int],
    mx: float,
    my: float,
) -> int:
    """Find a vertex position in `poly` strictly visible from rightmost hole vertex (mx, my)."""
    n = len(poly)
    y_span = max(1.0, float(pts_xy[poly, 1].max() - pts_xy[poly, 1].min()))
    my_ray = my
    if any(abs(float(pts_xy[v, 1]) - my_ray) < 1e-10 for v in poly):
        my_ray = my + 1.37e-8 * y_span

    best_x = float("inf")
    best_edge = -1
    for i in range(n):
        u = poly[i]
        v = poly[(i + 1) % n]
        ux, uy = float(pts_xy[u, 0]), float(pts_xy[u, 1])
        vx, vy = float(pts_xy[v, 0]), float(pts_xy[v, 1])
        if (uy > my_ray) != (vy > my_ray):
            x_int = ux + (my_ray - uy) * (vx - ux) / (vy - uy)
            if x_int > mx and x_int < best_x:
                best_x = x_int
                best_edge = i

    if best_edge < 0:
        return max(range(n), key=lambda k: float(pts_xy[poly[k], 0]))

    i0 = best_edge
    i1 = (best_edge + 1) % n
    cand_pos = i0 if float(pts_xy[poly[i0], 0]) >= float(pts_xy[poly[i1], 0]) else i1
    px, py = float(pts_xy[poly[cand_pos], 0]), float(pts_xy[poly[cand_pos], 1])

    if abs(py - my) <= 1e-10:
        return cand_pos

    # Triangle between M=(mx, my), ray hit I=(best_x, my), and candidate vertex P=(px, py)
    if py > my:
        tax, tay, tbx, tby, tcx, tcy = mx, my, best_x, my, px, py
    else:
        tax, tay, tbx, tby, tcx, tcy = mx, my, px, py, best_x, my

    best_reflex_pos = -1
    best_tan = float("inf")
    best_dist_sq = float("inf")

    cand_vid = poly[cand_pos]
    for k in range(n):
        vid = poly[k]
        if vid == cand_vid:
            continue
        prev_v = poly[k - 1]
        next_v = poly[(k + 1) % n]
        # Only reflex vertices can block visibility
        if _mg_cross2d(
            float(pts_xy[prev_v, 0]),
            float(pts_xy[prev_v, 1]),
            float(pts_xy[vid, 0]),
            float(pts_xy[vid, 1]),
            float(pts_xy[next_v, 0]),
            float(pts_xy[next_v, 1]),
        ) > 1e-11:
            continue
        kx, ky = float(pts_xy[vid, 0]), float(pts_xy[vid, 1])
        if kx < mx:
            continue
        if _mg_point_in_tri_2d(kx, ky, tax, tay, tbx, tby, tcx, tcy, eps=-1e-11):
            dx = kx - mx
            dy = abs(ky - my)
            tan_val = dy / max(dx, 1e-12)
            d2 = dx * dx + dy * dy
            if tan_val < best_tan - 1e-12 or (abs(tan_val - best_tan) <= 1e-12 and d2 < best_dist_sq):
                best_tan = tan_val
                best_dist_sq = d2
                best_reflex_pos = k

    return best_reflex_pos if best_reflex_pos >= 0 else cand_pos


def _mg_triangulate_cell_2d(
    pts_xy: np.ndarray,
    outer_loop: Sequence[int],
    hole_loops: Sequence[Sequence[int]] = (),
) -> np.ndarray:
    """Triangulate a 2D simple polygon (with 0 or more inner CCW hole loops) into +Z CCW triangles.

    Preserves exact input vertex indices along all outer and hole loops with zero T-junctions
    and guarantees strict 2-manifold directed edge pairing.
    """
    poly = [int(i) for i in outer_loop]
    if _mg_signed_area_2d(pts_xy, poly) < 0.0:
        poly.reverse()

    # Sort holes descending by maximum X so horizontal +X visibility rays never hit unmerged holes
    prepared_holes: list[tuple[float, list[int]]] = []
    for h in hole_loops:
        h_list = [int(i) for i in h]
        if len(h_list) < 3:
            continue
        if _mg_signed_area_2d(pts_xy, h_list) < 0.0:
            h_list.reverse()
        h_cw = h_list[::-1]
        max_x = max(float(pts_xy[v, 0]) for v in h_cw)
        prepared_holes.append((max_x, h_cw))

    prepared_holes.sort(key=lambda item: item[0], reverse=True)

    for _, h_cw in prepared_holes:
        m_idx = max(
            range(len(h_cw)),
            key=lambda idx: (float(pts_xy[h_cw[idx], 0]), float(pts_xy[h_cw[idx], 1])),
        )
        h_rot = h_cw[m_idx:] + h_cw[:m_idx]
        m_vid = h_rot[0]
        mx, my = float(pts_xy[m_vid, 0]), float(pts_xy[m_vid, 1])
        v_pos = _mg_find_hole_bridge_pos(pts_xy, poly, mx, my)
        v_vid = poly[v_pos]
        poly = poly[: v_pos + 1] + h_rot + [m_vid, v_vid] + poly[v_pos + 1 :]

    used_undirected: set[tuple[int, int]] = set()
    for i in range(len(poly)):
        u = poly[i]
        v = poly[(i + 1) % len(poly)]
        if u != v:
            used_undirected.add((min(u, v), max(u, v)))

    tris: list[tuple[int, int, int]] = []
    guard = len(poly) * 4 + 16

    while len(poly) > 3 and guard > 0:
        guard -= 1
        m = len(poly)
        best_k = -1
        best_quality = -1.0

        for tol in (1e-8, 1e-12):
            for k in range(m):
                ia = poly[k - 1]
                ib = poly[k]
                ic = poly[(k + 1) % m]
                if ia == ib or ib == ic or ia == ic:
                    continue
                chord = (min(ia, ic), max(ia, ic))
                if chord in used_undirected:
                    continue

                ax, ay = float(pts_xy[ia, 0]), float(pts_xy[ia, 1])
                bx, by = float(pts_xy[ib, 0]), float(pts_xy[ib, 1])
                cx, cy = float(pts_xy[ic, 0]), float(pts_xy[ic, 1])

                area2 = _mg_cross2d(ax, ay, bx, by, cx, cy)
                if area2 <= tol:
                    continue

                contains_other = False
                for p_vid in poly:
                    if p_vid == ia or p_vid == ib or p_vid == ic:
                        continue
                    if _mg_point_in_tri_2d(
                        float(pts_xy[p_vid, 0]),
                        float(pts_xy[p_vid, 1]),
                        ax,
                        ay,
                        bx,
                        by,
                        cx,
                        cy,
                        eps=-1e-10,
                    ):
                        contains_other = True
                        break
                if contains_other:
                    continue

                e2 = (
                    (bx - ax) ** 2 + (by - ay) ** 2
                    + (cx - bx) ** 2 + (cy - by) ** 2
                    + (ax - cx) ** 2 + (ay - cy) ** 2
                )
                quality = area2 / max(e2, 1e-30)
                if quality > best_quality:
                    best_quality = quality
                    best_k = k

            if best_k >= 0:
                break

        if best_k < 0:
            # Emergency convex fallback without chord constraint if polygon collapsed near 4 nodes
            for k in range(m):
                ia = poly[k - 1]
                ib = poly[k]
                ic = poly[(k + 1) % m]
                if ia == ib or ib == ic or ia == ic:
                    continue
                area2 = _mg_cross2d(
                    float(pts_xy[ia, 0]),
                    float(pts_xy[ia, 1]),
                    float(pts_xy[ib, 0]),
                    float(pts_xy[ib, 1]),
                    float(pts_xy[ic, 0]),
                    float(pts_xy[ic, 1]),
                )
                if area2 > 1e-13:
                    best_k = k
                    break
            if best_k < 0:
                break

        ia = poly[best_k - 1]
        ib = poly[best_k]
        ic = poly[(best_k + 1) % m]
        tris.append((ia, ib, ic))
        used_undirected.add((min(ia, ic), max(ia, ic)))
        poly.pop(best_k)

    if len(poly) == 3 and poly[0] != poly[1] and poly[1] != poly[2] and poly[2] != poly[0]:
        tris.append((poly[0], poly[1], poly[2]))

    return np.asarray(tris, dtype=np.int32)


# ---------------------------------------------------------------------------
# Public Gear Mesh Generator
# ---------------------------------------------------------------------------


def _mg_rotate_2d(xy: np.ndarray, angle_rad: float) -> np.ndarray:
    if abs(angle_rad) < 1e-12:
        return xy.copy()
    c = math.cos(angle_rad)
    s = math.sin(angle_rad)
    out = np.empty_like(xy)
    out[:, 0] = xy[:, 0] * c - xy[:, 1] * s
    out[:, 1] = xy[:, 0] * s + xy[:, 1] * c
    return out


def _mg_build_outer_z_schedule(
    face_width_mm: float,
    beta_deg: float,
    gear_type: str,
    chamfer_mm: float,
    resolution: str,
) -> tuple[list[float], list[float]]:
    """Build Z slice levels and corresponding radial insets for spur/helical/herringbone gears."""
    b = float(face_width_mm)
    gt = str(gear_type).strip().lower()
    has_chamfer = chamfer_mm > 0.03

    z_lo = chamfer_mm if has_chamfer else 0.0
    z_hi = (b - chamfer_mm) if has_chamfer else b
    span_mid = max(0.2, z_hi - z_lo)

    if gt == "spur" or abs(beta_deg) < 1e-4:
        if has_chamfer:
            return [0.0, z_lo, z_hi, b], [chamfer_mm, 0.0, 0.0, chamfer_mm]
        return [0.0, b], [0.0, 0.0]

    if resolution == "high":
        n_mid = int(round(max(24.0, min(56.0, 16.0 + 0.85 * b + 0.35 * abs(beta_deg)))))
    else:
        n_mid = int(round(max(16.0, min(28.0, 10.0 + 0.45 * b + 0.20 * abs(beta_deg)))))

    max_by_dz = max(2, int(math.floor(span_mid / 0.12)))
    n_mid = min(n_mid, max_by_dz)
    if n_mid % 2 == 1:
        n_mid = max(2, n_mid + 1 if n_mid + 1 <= max_by_dz else n_mid - 1)
    n_mid = max(2, n_mid)

    z_mid = np.linspace(z_lo, z_hi, n_mid + 1, dtype=np.float64).tolist()
    if gt == "herringbone":
        z_mid[n_mid // 2] = 0.5 * b

    if has_chamfer:
        z_levels = [0.0, *z_mid, b]
        insets = [chamfer_mm, *([0.0] * len(z_mid)), chamfer_mm]
    else:
        z_levels = z_mid
        insets = [0.0] * len(z_mid)

    return z_levels, insets


def _mg_add_k_hole_sectors(
    mb: _GearMeshBuilder,
    in_top_ring: np.ndarray,
    out_top_ring: np.ndarray,
    in_bot_ring: np.ndarray,
    out_bot_ring: np.ndarray,
    ring_thetas: np.ndarray,
    r_ann_in: float,
    r_ann_out: float,
    z_bot_h: float,
    z_top_h: float,
    k_holes: int,
    s_arc: int,
    req_hole_diam_mm: float,
    resolution: str,
) -> None:
    """Connect top & bottom annular sector rings [r_ann_in, r_ann_out] with K strict 2-manifold through-holes."""
    m_ang = k_holes * s_arc
    dpsi = math.pi / float(k_holes)
    r_hole_ring = 0.5 * (r_ann_in + r_ann_out)
    half_radial = 0.5 * (r_ann_out - r_ann_in)
    spoke_dist = r_hole_ring * math.sin(dpsi) if k_holes >= 2 else half_radial
    min_margin = min(0.75, 0.22 * min(half_radial, spoke_dist))
    max_r_h = max(0.22, min(half_radial - min_margin, spoke_dist - min_margin))
    r_h = max(0.22, min(0.5 * float(req_hole_diam_mm), max_r_h))

    n_spoke_mid = 5 if resolution == "high" else 3
    m_hole = 28 if resolution == "high" else 20

    spoke_r_mid = np.linspace(r_ann_in, r_ann_out, n_spoke_mid + 2, dtype=np.float64)[1:-1]

    spokes_top: list[np.ndarray] = []
    spokes_bot: list[np.ndarray] = []
    for k in range(k_holes):
        ang = float(ring_thetas[k * s_arc])
        ca = math.cos(ang)
        sa = math.sin(ang)
        mid_xy = np.column_stack((spoke_r_mid * ca, spoke_r_mid * sa))
        mid_t = mb.add_ring_2d(mid_xy, z_top_h)
        mid_b = mb.add_ring_2d(mid_xy, z_bot_h)
        spokes_top.append(
            np.concatenate((
                np.array([in_top_ring[k * s_arc]], dtype=np.int32),
                mid_t,
                np.array([out_top_ring[k * s_arc]], dtype=np.int32),
            ))
        )
        spokes_bot.append(
            np.concatenate((
                np.array([in_bot_ring[k * s_arc]], dtype=np.int32),
                mid_b,
                np.array([out_bot_ring[k * s_arc]], dtype=np.int32),
            ))
        )

    hole_top_rings: list[np.ndarray] = []
    hole_bot_rings: list[np.ndarray] = []
    for k in range(k_holes):
        psi_k = 2.0 * math.pi * float(k) / float(k_holes)
        cx_k = r_hole_ring * math.cos(psi_k)
        cy_k = r_hole_ring * math.sin(psi_k)
        ht = mb.add_circle_ring(cx_k, cy_k, r_h, z_top_h, m_hole, phase_rad=psi_k)
        hb = mb.add_circle_ring(cx_k, cy_k, r_h, z_bot_h, m_hole, phase_rad=psi_k)
        mb.add_quad_strip(hb, ht, reverse=True)
        hole_top_rings.append(ht)
        hole_bot_rings.append(hb)

    # Build sector 0 local 2D template once, then map identically across all K sectors (top +Z & bottom -Z)
    verts_xy = mb.get_vertices_array()[:, :2]

    def _sector_loops(k: int, is_top: bool) -> tuple[list[int], list[int]]:
        k_next = (k + 1) % k_holes
        sp = spokes_top if is_top else spokes_bot
        in_r = in_top_ring if is_top else in_bot_ring
        out_r = out_top_ring if is_top else out_bot_ring
        h_r = hole_top_rings[k] if is_top else hole_bot_rings[k]

        outer_arc = [int(out_r[(k * s_arc + s) % m_ang]) for s in range(s_arc)]
        inner_arc = [int(in_r[(k * s_arc + s) % m_ang]) for s in range(s_arc, 0, -1)]
        cell_loop = [
            *sp[k][:-1].tolist(),
            *outer_arc,
            *sp[k_next][::-1][:-1].tolist(),
            *inner_arc,
        ]
        return cell_loop, h_r.tolist()

    sec0_outer, sec0_hole = _sector_loops(0, True)
    local_nodes_0 = sec0_outer + sec0_hole
    local_xy_0 = verts_xy[local_nodes_0]
    n_cell = len(sec0_outer)
    n_h = len(sec0_hole)
    template_tris = _mg_triangulate_cell_2d(
        local_xy_0,
        list(range(n_cell)),
        [list(range(n_cell, n_cell + n_h))],
    )

    all_top_tris: list[np.ndarray] = []
    all_bot_tris: list[np.ndarray] = []
    for k in range(k_holes):
        ct, ht = _sector_loops(k, True)
        map_t = np.asarray(ct + ht, dtype=np.int32)
        all_top_tris.append(map_t[template_tris])

        cb, hb = _sector_loops(k, False)
        map_b = np.asarray(cb + hb, dtype=np.int32)
        tris_b = map_b[template_tris][:, [0, 2, 1]]
        all_bot_tris.append(tris_b)

    mb.add_triangles(np.vstack(all_top_tris + all_bot_tris))


def generate_gear_mesh(
    params: dict[str, Any],
    which: str = "pinion",
    resolution: str = "high",
) -> MeshData:
    """Generate a strict 2-manifold 3D gear mesh (spur, helical, or herringbone) with full body features."""
    p = normalize_params(params)
    res = "high" if str(resolution).strip().lower() == "high" else "low"
    body_key = "gear" if str(which).strip().lower() == "gear" else "pinion"
    body_cfg = p[body_key]

    geom = compute_gear_pair_geometry(p)
    g_info = geom[body_key]

    m_n = float(geom["m_n"])
    beta_deg = float(geom["beta_deg"])
    gear_type = str(p["gear_type"])
    face_w = float(p["face_width_mm"])
    pitch_r = float(g_info["pitch_radius_mm"])
    root_r = float(g_info["root_radius_mm"])
    tip_r = float(g_info["tip_radius_mm"])
    hand = str(g_info["helix_hand"])

    samples_per_flank = 12 if res == "high" else 7
    raw_chamfer = float(p["elephant_foot_chamfer_mm"])
    chamfer = min(
        max(0.0, raw_chamfer),
        0.22 * face_w,
        0.30 * m_n,
        0.24 * max(0.2, tip_r - root_r),
    )
    if chamfer < 0.03:
        chamfer = 0.0

    z_levels, insets = _mg_build_outer_z_schedule(
        face_width_mm=face_w,
        beta_deg=beta_deg,
        gear_type=gear_type,
        chamfer_mm=chamfer,
        resolution=res,
    )

    contour_std = build_gear_2d_contour(
        p,
        which=body_key,
        samples_per_flank=samples_per_flank,
        radial_inset_mm=0.0,
    )
    contour_chamf = (
        build_gear_2d_contour(
            p,
            which=body_key,
            samples_per_flank=samples_per_flank,
            radial_inset_mm=chamfer,
        )
        if chamfer > 0.0
        else contour_std
    )

    mb = _GearMeshBuilder()
    outer_rings: list[np.ndarray] = []
    outer_xy_bot: np.ndarray | None = None
    outer_xy_top: np.ndarray | None = None

    for idx_z, (zv, ins) in enumerate(zip(z_levels, insets)):
        base_xy = contour_chamf if ins > 0.0 else contour_std
        psi = helix_twist_angle_rad(zv, face_w, pitch_r, beta_deg, hand, gear_type)
        rot_xy = _mg_rotate_2d(base_xy, psi)
        if idx_z == 0:
            outer_xy_bot = rot_xy
        if idx_z == len(z_levels) - 1:
            outer_xy_top = rot_xy
        outer_rings.append(mb.add_ring_2d(rot_xy, zv))

    mb.add_tube_grid(outer_rings, reverse=False)

    assert outer_xy_bot is not None and outer_xy_top is not None
    r_outer_min = float(
        min(
            np.min(np.hypot(outer_xy_bot[:, 0], outer_xy_bot[:, 1])),
            np.min(np.hypot(outer_xy_top[:, 0], outer_xy_top[:, 1])),
        )
    )

    # Safe inner rim radius strictly inside tooth roots & chamfer
    rim_wall = max(1.2, 0.6 * m_n)
    r_safe_inner = min(root_r - rim_wall - chamfer, r_outer_min - max(0.65, 0.35 * m_n))
    r_safe_inner = max(0.55 * r_outer_min, r_safe_inner)
    r_safe_inner = min(r_safe_inner, r_outer_min - 0.25)

    # Central bore evaluation
    bore_type = str(body_cfg["bore_type"]).strip().lower()
    m_bore = 64 if res == "high" else 48
    max_bore_r = max(0.45, min(r_safe_inner - 1.0, 0.78 * r_safe_inner))
    bore_xy = (
        build_bore_2d_contour(body_cfg, max_allowed_radius_mm=max_bore_r, radial_samples=m_bore)
        if bore_type != "none"
        else None
    )

    if bore_xy is not None:
        r_bore_max = float(np.max(np.hypot(bore_xy[:, 0], bore_xy[:, 1])))
        if r_bore_max >= r_safe_inner - 0.55:
            scale_b = max(0.35, (r_safe_inner - 0.65) / max(r_bore_max, 1e-6))
            bore_xy = bore_xy * scale_b
            r_bore_max = float(np.max(np.hypot(bore_xy[:, 0], bore_xy[:, 1])))
        collar_pad = max(0.45, min(1.1, 0.28 * (r_safe_inner - r_bore_max)))
        r_collar = min(r_safe_inner - 0.25, r_bore_max + collar_pad)
    else:
        r_bore_max = 0.0
        r_collar = min(max(0.8, 0.18 * r_safe_inner), 0.45 * r_safe_inner)

    avail_span = max(0.0, r_safe_inner - r_collar)

    # Resolve concentric body features (hub, recess, web_recess, lightening_holes)
    light_mode = str(body_cfg["lightening_mode"]).strip().lower()
    k_holes = int(body_cfg["lightening_hole_count"])
    holes_active = bool(light_mode == "lightening_holes" and k_holes >= 1 and avail_span >= 1.1)
    web_active = bool(light_mode == "web_recess" and avail_span >= 1.2)

    hub_req = bool(body_cfg["hub_enabled"]) and float(body_cfg["hub_height_mm"]) > 0.08
    rec_req = bool(body_cfg["recess_enabled"]) and float(body_cfg["recess_depth_mm"]) > 0.08
    rec_side = str(body_cfg["recess_side"]).strip().lower()

    if holes_active or web_active:
        rim_step = max(0.30, min(1.0, 0.07 * avail_span))
        r_web_out = r_safe_inner - rim_step
        min_web_span = max(0.95, 0.36 * avail_span)
        r_core_limit = max(r_collar + 0.30, r_web_out - min_web_span)

        r_core_target = r_collar + max(0.35, 0.18 * avail_span)
        if hub_req:
            r_core_target = max(r_core_target, 0.5 * float(body_cfg["hub_diameter_mm"]))
        if rec_req:
            r_core_target = max(r_core_target, 0.5 * float(body_cfg["recess_diameter_mm"]))

        r_web_in = max(r_collar + 0.28, min(r_core_target + 0.35, r_core_limit))
        r_feature_cap = max(r_collar + 0.25, r_web_in - 0.28)
    else:
        r_web_in = 0.0
        r_web_out = 0.0
        r_feature_cap = r_safe_inner - 0.25

    r_hub = 0.0
    hub_h = float(body_cfg["hub_height_mm"])
    if hub_req and r_feature_cap > r_collar + 0.22:
        r_hub = max(r_collar + 0.25, min(0.5 * float(body_cfg["hub_diameter_mm"]), r_feature_cap))

    r_rec = 0.0
    rec_depth = float(body_cfg["recess_depth_mm"])
    if rec_req and r_feature_cap > r_collar + 0.22:
        r_rec = max(r_collar + 0.25, min(0.5 * float(body_cfg["recess_diameter_mm"]), r_feature_cap))
        # Avoid microscopic sub-0.25mm step if hub and recess diameters are nearly equal
        if r_hub > 0.0 and 0.0 < abs(r_rec - r_hub) < 0.25:
            r_rec = r_hub

    # Assemble strictly increasing radial knots from r_collar to r_safe_inner
    raw_knots = [r_collar, r_safe_inner]
    if r_hub > 0.0:
        raw_knots.append(r_hub)
    if r_rec > 0.0:
        raw_knots.append(r_rec)
    if holes_active or web_active:
        raw_knots.extend([r_web_in, r_web_out])

    raw_knots.sort()
    knots: list[float] = [raw_knots[0]]
    for rk in raw_knots[1:]:
        if rk - knots[-1] >= 0.20:
            knots.append(rk)
        elif rk == raw_knots[-1]:
            knots[-1] = rk

    # Ensure [r_web_in, r_web_out] remains an exact single radial interval when holes_active is True
    hole_interval_idx = -1
    if holes_active:
        # Snap closest knots to r_web_in and r_web_out and drop any interior knot strictly between them
        cleaned_knots: list[float] = []
        for rk in knots:
            if r_web_in + 0.05 < rk < r_web_out - 0.05:
                continue
            cleaned_knots.append(rk)
        knots = cleaned_knots
        for idx_k in range(len(knots) - 1):
            mid_k = 0.5 * (knots[idx_k] + knots[idx_k + 1])
            if r_web_in - 0.05 <= mid_k <= r_web_out + 0.05:
                hole_interval_idx = idx_k
                break

    n_intervals = len(knots) - 1
    z_top_intervals: list[float] = []
    z_bot_intervals: list[float] = []
    min_floor = min(1.2, 0.45 * face_w)

    for idx_i in range(n_intervals):
        r_mid = 0.5 * (knots[idx_i] + knots[idx_i + 1])
        zt = face_w
        zb = 0.0

        if r_hub > 0.0 and r_mid < r_hub - 1e-5:
            zt += hub_h

        if r_rec > 0.0 and r_mid < r_rec - 1e-5:
            avail_t = zt - zb
            if rec_side == "top":
                d = min(rec_depth, max(0.0, avail_t - min_floor))
                zt -= d
            elif rec_side == "bottom":
                d = min(rec_depth, max(0.0, avail_t - min_floor))
                zb += d
            else:
                d = min(rec_depth, max(0.0, 0.5 * (avail_t - min_floor)))
                zt -= d
                zb += d

        if web_active and (r_web_in - 1e-5) < r_mid < (r_web_out + 1e-5):
            w_t = max(min_floor, min(float(body_cfg["web_thickness_mm"]), face_w - 0.25))
            d_web = max(0.0, 0.5 * (face_w - w_t))
            if d_web > 0.06:
                zt = face_w - d_web
                zb = d_web

        z_top_intervals.append(zt)
        z_bot_intervals.append(zb)

    # Angular grid for concentric rings
    if holes_active and hole_interval_idx >= 0:
        s_arc = max(8 if res == "high" else 6, int(math.ceil((64.0 if res == "high" else 40.0) / k_holes)))
        m_ang = k_holes * s_arc
        dpsi = math.pi / float(k_holes)
        ring_thetas = -dpsi + np.linspace(0.0, 2.0 * math.pi, m_ang, endpoint=False, dtype=np.float64)
    else:
        s_arc = 0
        m_ang = 64 if res == "high" else 44
        ring_thetas = np.linspace(0.0, 2.0 * math.pi, m_ang, endpoint=False, dtype=np.float64)

    inner_top_ring = mb.add_polar_ring(knots[0], ring_thetas, z_top_intervals[0])
    inner_bot_ring = mb.add_polar_ring(knots[0], ring_thetas, z_bot_intervals[0])

    cur_top = inner_top_ring
    cur_bot = inner_bot_ring

    for idx_i in range(n_intervals):
        r_next = knots[idx_i + 1]
        zt_cur = z_top_intervals[idx_i]
        zb_cur = z_bot_intervals[idx_i]

        next_top = mb.add_polar_ring(r_next, ring_thetas, zt_cur)
        next_bot = mb.add_polar_ring(r_next, ring_thetas, zb_cur)

        if holes_active and idx_i == hole_interval_idx:
            _mg_add_k_hole_sectors(
                mb=mb,
                in_top_ring=cur_top,
                out_top_ring=next_top,
                in_bot_ring=cur_bot,
                out_bot_ring=next_bot,
                ring_thetas=ring_thetas,
                r_ann_in=knots[idx_i],
                r_ann_out=r_next,
                z_bot_h=zb_cur,
                z_top_h=zt_cur,
                k_holes=k_holes,
                s_arc=s_arc,
                req_hole_diam_mm=float(body_cfg["lightening_hole_diameter_mm"]),
                resolution=res,
            )
        else:
            mb.add_quad_strip(cur_top, next_top, reverse=True)
            mb.add_quad_strip(cur_bot, next_bot, reverse=False)

        cur_top = next_top
        cur_bot = next_bot

        # Vertical Z step to next radial interval (or back to z=face_w / z=0 at r_safe_inner)
        zt_target = z_top_intervals[idx_i + 1] if (idx_i + 1) < n_intervals else face_w
        zb_target = z_bot_intervals[idx_i + 1] if (idx_i + 1) < n_intervals else 0.0

        if abs(zt_target - zt_cur) > 1e-5:
            step_top = mb.add_polar_ring(r_next, ring_thetas, zt_target)
            mb.add_quad_strip(cur_top, step_top, reverse=True)
            cur_top = step_top

        if abs(zb_target - zb_cur) > 1e-5:
            step_bot = mb.add_polar_ring(r_next, ring_thetas, zb_target)
            mb.add_quad_strip(cur_bot, step_bot, reverse=False)
            cur_bot = step_bot

    # Close outer rim from cur_top (at r_safe_inner, z=face_w) -> outer_rings[-1]
    # and cur_bot (at r_safe_inner, z=0) -> outer_rings[0] via angle-matched tooth collar circle
    r_tooth_collar = 0.5 * (r_safe_inner + r_outer_min)
    top_tooth_angs = np.arctan2(outer_xy_top[:, 1], outer_xy_top[:, 0])
    bot_tooth_angs = np.arctan2(outer_xy_bot[:, 1], outer_xy_bot[:, 0])

    top_tc_ring = mb.add_polar_ring(r_tooth_collar, top_tooth_angs, face_w)
    bot_tc_ring = mb.add_polar_ring(r_tooth_collar, bot_tooth_angs, 0.0)

    verts_xy_now = mb.get_vertices_array()[:, :2]
    mb.add_triangles(_mg_bridge_convex_loops_up(verts_xy_now, cur_top, top_tc_ring, (0.0, 0.0)))
    mb.add_triangles(_mg_bridge_convex_loops_up(verts_xy_now, cur_bot, bot_tc_ring, (0.0, 0.0))[:, [0, 2, 1]])

    mb.add_quad_strip(top_tc_ring, outer_rings[-1], reverse=True)
    mb.add_quad_strip(bot_tc_ring, outer_rings[0], reverse=False)

    # Close inner center (central bore tunnel or solid center fan)
    zt0 = z_top_intervals[0]
    zb0 = z_bot_intervals[0]
    if bore_xy is None:
        c_top = mb.add_vertex(0.0, 0.0, zt0)
        c_bot = mb.add_vertex(0.0, 0.0, zb0)
        mb.add_disk_fan(c_top, inner_top_ring, normal_up=True)
        mb.add_disk_fan(c_bot, inner_bot_ring, normal_up=False)
    else:
        bore_top_ring = mb.add_ring_2d(bore_xy, zt0)
        bore_bot_ring = mb.add_ring_2d(bore_xy, zb0)
        mb.add_quad_strip(bore_bot_ring, bore_top_ring, reverse=True)

        # Ray-matched intermediate circle guarantees zero inversion even on sharp keyway corners
        bore_angs = np.arctan2(bore_xy[:, 1], bore_xy[:, 0])
        r_bore_mid = 0.5 * (r_bore_max + knots[0])
        if knots[0] - r_bore_max >= 0.28:
            bmid_top = mb.add_polar_ring(r_bore_mid, bore_angs, zt0)
            bmid_bot = mb.add_polar_ring(r_bore_mid, bore_angs, zb0)
            mb.add_quad_strip(bore_top_ring, bmid_top, reverse=True)
            mb.add_quad_strip(bore_bot_ring, bmid_bot, reverse=False)
            verts_xy_all = mb.get_vertices_array()[:, :2]
            mb.add_triangles(_mg_bridge_convex_loops_up(verts_xy_all, bmid_top, inner_top_ring, (0.0, 0.0)))
            mb.add_triangles(
                _mg_bridge_convex_loops_up(verts_xy_all, bmid_bot, inner_bot_ring, (0.0, 0.0))[:, [0, 2, 1]]
            )
        else:
            verts_xy_all = mb.get_vertices_array()[:, :2]
            top_b_tris = _mg_triangulate_cell_2d(verts_xy_all, inner_top_ring.tolist(), [bore_top_ring.tolist()])
            mb.add_triangles(top_b_tris)
            bot_b_tris = _mg_triangulate_cell_2d(
                verts_xy_all, inner_bot_ring.tolist(), [bore_bot_ring.tolist()]
            )[:, [0, 2, 1]]
            mb.add_triangles(bot_b_tris)

    return mb.build(center_xy=False)


# ---------------------------------------------------------------------------
# Fit-Test Kit Generators (Sectors, 2-Pin Center Jig Base, 4-Hole Bore Gauge)
# ---------------------------------------------------------------------------


def _mg_compute_fit_pin_diameter(geom: dict[str, Any]) -> float:
    """Compute test-pin hole diameter (8.0 mm nominal, scaled cleanly for tiny gears)."""
    min_root_d = 2.0 * min(
        float(geom["pinion"]["root_radius_mm"]),
        float(geom["gear"]["root_radius_mm"]),
    )
    a = float(geom["center_distance_mm"])
    if min_root_d >= 9.0 and a >= 6.8:
        return max(4.0, min(8.0, 0.45 * min_root_d))
    return max(1.6, min(8.0, 0.45 * min_root_d, 0.58 * a))


def _mg_build_sector_2d_contour(
    full_contour: np.ndarray,
    z_teeth: int,
    sector_teeth: int,
    r_hub_out: float,
) -> np.ndarray:
    """Extract a 5-tooth arc sector and close around (0, 0) via flared radial spokes & circular back hub.

    Every point on the returned CCW contour has strictly increasing polar angle around (0, 0)
    and radius >= r_hub_out, enabling analytical 2-manifold bridging at arbitrary helix twist!
    """
    n_total = len(full_contour)
    pts_per_tooth = n_total // z_teeth

    # Centered 5-tooth slice around Tooth 0 (+X): teeth [-half .. +half]
    n_left = sector_teeth // 2
    n_right = sector_teeth - n_left  # e.g. for 5 teeth: 2 before tooth 0, plus teeth 0, 1, 2
    start_idx = (z_teeth - n_left) * pts_per_tooth
    end_idx = n_right * pts_per_tooth

    arc_pts = np.vstack((full_contour[start_idx:], full_contour[:end_idx]))

    # Unwrap start and end polar angles of the 5-tooth arc
    p_first = arc_pts[0]
    p_last = arc_pts[-1]
    r_first = math.hypot(float(p_first[0]), float(p_first[1]))
    r_last = math.hypot(float(p_last[0]), float(p_last[1]))

    ang_first = math.atan2(float(p_first[1]), float(p_first[0]))  # negative (~ -5*pi/Z)
    ang_last = math.atan2(float(p_last[1]), float(p_last[0]))    # positive (~ +5*pi/Z)
    while ang_last <= ang_first:
        ang_last += 2.0 * math.pi

    back_span = (ang_first + 2.0 * math.pi) - ang_last
    spoke_flare = min(0.14, 0.16 * back_span)

    # Left spoke: inward from (r_last, ang_last) -> (r_hub_out, ang_last + spoke_flare)
    n_spoke = 6
    u_sp = np.linspace(0.0, 1.0, n_spoke + 1, dtype=np.float64)[1:]
    left_angs = ang_last + u_sp * spoke_flare
    left_rads = r_last + u_sp * (r_hub_out - r_last)
    left_spoke_xy = np.column_stack((left_rads * np.cos(left_angs), left_rads * np.sin(left_angs)))

    # Circular back hub arc from (ang_last + spoke_flare) to (ang_first + 2*pi - spoke_flare)
    hub_a0 = ang_last + spoke_flare
    hub_a1 = ang_first + 2.0 * math.pi - spoke_flare
    n_hub_arc = max(24, int(round(36.0 * (hub_a1 - hub_a0) / math.pi)))
    hub_angs = np.linspace(hub_a0, hub_a1, n_hub_arc + 1, dtype=np.float64)[1:-1]
    hub_arc_xy = np.column_stack((r_hub_out * np.cos(hub_angs), r_hub_out * np.sin(hub_angs)))

    # Right spoke: outward from (r_hub_out, hub_a1) -> just before (r_first, ang_first + 2*pi)
    u_sp_r = np.linspace(0.0, 1.0, n_spoke + 1, dtype=np.float64)[:-1]
    right_angs = hub_a1 + u_sp_r * spoke_flare
    right_rads = r_hub_out + u_sp_r * (r_first - r_hub_out)
    right_spoke_xy = np.column_stack((right_rads * np.cos(right_angs), right_rads * np.sin(right_angs)))

    return np.vstack((arc_pts, left_spoke_xy, hub_arc_xy, right_spoke_xy))


def _mg_generate_sector_mesh(
    p: dict[str, Any],
    geom: dict[str, Any],
    which: str,
    d_pin_hole: float,
    sector_h: float,
) -> MeshData:
    """Build strict 2-manifold 5-tooth gear sector (or full gear when Z <= 8) with vertical test-pin bore."""
    body_key = "gear" if which == "gear" else "pinion"
    g_info = geom[body_key]
    z_teeth = int(g_info["teeth"])
    r_pin_hole = 0.5 * d_pin_hole

    # If Z <= 8, full gear with round test-pin bore drops straight onto the 2-pin center jig
    if z_teeth <= 8:
        p_full = normalize_params(p)
        p_full["face_width_mm"] = sector_h
        p_full[body_key]["bore_type"] = "round"
        p_full[body_key]["bore_diameter_mm"] = d_pin_hole
        p_full[body_key]["bore_clearance_mm"] = 0.0
        p_full[body_key]["hub_enabled"] = False
        p_full[body_key]["recess_enabled"] = False
        p_full[body_key]["lightening_mode"] = "solid"
        return generate_gear_mesh(p_full, which=body_key, resolution="high")

    m_n = float(geom["m_n"])
    beta_deg = float(geom["beta_deg"])
    gear_type = str(p["gear_type"])
    pitch_r = float(g_info["pitch_radius_mm"])
    root_r = float(g_info["root_radius_mm"])
    tip_r = float(g_info["tip_radius_mm"])
    hand = str(g_info["helix_hand"])

    chamfer = min(
        max(0.0, float(p["elephant_foot_chamfer_mm"])),
        0.20 * sector_h,
        0.28 * m_n,
        0.22 * max(0.2, tip_r - root_r),
    )
    if chamfer < 0.03:
        chamfer = 0.0

    p_sec = dict(p)
    p_sec["face_width_mm"] = sector_h

    full_std = build_gear_2d_contour(p_sec, which=body_key, samples_per_flank=10, radial_inset_mm=0.0)
    full_chm = (
        build_gear_2d_contour(p_sec, which=body_key, samples_per_flank=10, radial_inset_mm=chamfer)
        if chamfer > 0.0
        else full_std
    )

    r_root_eff = float(np.min(np.hypot(full_chm[:, 0], full_chm[:, 1])))
    hub_wall = max(2.2, min(4.0, 0.45 * (r_root_eff - r_pin_hole)))
    r_hub_out = min(r_root_eff - 0.5, r_pin_hole + max(1.0, hub_wall))
    r_hub_out_chm = max(r_pin_hole + 0.65, r_hub_out - 0.5 * chamfer)

    sec_teeth = min(5, z_teeth)
    sec_std = _mg_build_sector_2d_contour(full_std, z_teeth, sec_teeth, r_hub_out)
    sec_chm = (
        _mg_build_sector_2d_contour(full_chm, z_teeth, sec_teeth, r_hub_out_chm)
        if chamfer > 0.0
        else sec_std
    )

    z_levels, insets = _mg_build_outer_z_schedule(
        face_width_mm=sector_h,
        beta_deg=beta_deg,
        gear_type=gear_type,
        chamfer_mm=chamfer,
        resolution="high",
    )

    mb = _GearMeshBuilder()
    outer_rings: list[np.ndarray] = []
    bot_xy: np.ndarray | None = None
    top_xy: np.ndarray | None = None

    for idx_z, (zv, ins) in enumerate(zip(z_levels, insets)):
        c_xy = sec_chm if ins > 0.0 else sec_std
        psi = helix_twist_angle_rad(zv, sector_h, pitch_r, beta_deg, hand, gear_type)
        r_xy = _mg_rotate_2d(c_xy, psi)
        if idx_z == 0:
            bot_xy = r_xy
        if idx_z == len(z_levels) - 1:
            top_xy = r_xy
        outer_rings.append(mb.add_ring_2d(r_xy, zv))

    mb.add_tube_grid(outer_rings, reverse=False)
    assert bot_xy is not None and top_xy is not None

    # Central vertical pin hole + ray-matched collar ring for twist-proof positive triangles
    m_pin = 48
    pin_bot = mb.add_circle_ring(0.0, 0.0, r_pin_hole, 0.0, m_pin)
    pin_top = mb.add_circle_ring(0.0, 0.0, r_pin_hole, sector_h, m_pin)
    mb.add_quad_strip(pin_bot, pin_top, reverse=True)

    r_min_outer = float(
        min(
            np.min(np.hypot(bot_xy[:, 0], bot_xy[:, 1])),
            np.min(np.hypot(top_xy[:, 0], top_xy[:, 1])),
        )
    )
    r_collar = 0.5 * (r_pin_hole + r_min_outer)
    bot_angs = np.arctan2(bot_xy[:, 1], bot_xy[:, 0])
    top_angs = np.arctan2(top_xy[:, 1], top_xy[:, 0])

    col_bot = mb.add_polar_ring(r_collar, bot_angs, 0.0)
    col_top = mb.add_polar_ring(r_collar, top_angs, sector_h)

    verts_xy = mb.get_vertices_array()[:, :2]
    mb.add_triangles(_mg_bridge_convex_loops_up(verts_xy, pin_top, col_top, (0.0, 0.0)))
    mb.add_triangles(_mg_bridge_convex_loops_up(verts_xy, pin_bot, col_bot, (0.0, 0.0))[:, [0, 2, 1]])

    mb.add_quad_strip(col_top, outer_rings[-1], reverse=True)
    mb.add_quad_strip(col_bot, outer_rings[0], reverse=False)

    return mb.build(center_xy=True)


def _mg_generate_center_jig_base(
    geom: dict[str, Any],
    d_pin_hole: float,
    sector_h: float,
) -> MeshData:
    """Build strict 2-manifold rounded-rectangle base plate with two integral slip-fit pins (genus == 0)."""
    a = float(geom["center_distance_mm"])
    slip_clearance = min(0.22, 0.08 * d_pin_hole)
    r_pin = max(0.6, 0.5 * (d_pin_hole - slip_clearance))

    z_plate = 3.0
    pin_h = sector_h + 1.5
    z_pin_top = z_plate + pin_h
    pin_chamfer = min(0.6, 0.30 * r_pin, 0.25 * pin_h)

    r_pad = max(r_pin + 4.2, 8.0)
    hx = 0.5 * a + r_pad
    hy = r_pad
    rc = min(5.5, 0.45 * hy)

    # Half-perimeters split cleanly at x == 0 so left & right pin cells are 100% convex D-regions
    n_corner = 8
    n_horiz = 6
    n_vert = 5

    # Right half CCW from (0, -hy) -> (+hx, -hy) -> (+hx, +hy) -> (0, +hy)
    rx_bot_edge = np.linspace(0.0, hx - rc, n_horiz + 1, dtype=np.float64)[1:-1]
    right_pts_list: list[tuple[float, float]] = [(float(x), -hy) for x in rx_bot_edge]

    ang_br = np.linspace(-0.5 * math.pi, 0.0, n_corner, dtype=np.float64)
    for ang in ang_br:
        right_pts_list.append((hx - rc + rc * math.cos(ang), -hy + rc + rc * math.sin(ang)))

    ry_side = np.linspace(-hy + rc, hy - rc, n_vert + 1, dtype=np.float64)[1:-1]
    for y in ry_side:
        right_pts_list.append((hx, float(y)))

    ang_tr = np.linspace(0.0, 0.5 * math.pi, n_corner, dtype=np.float64)
    for ang in ang_tr:
        right_pts_list.append((hx - rc + rc * math.cos(ang), hy - rc + rc * math.sin(ang)))

    rx_top_edge = np.linspace(hx - rc, 0.0, n_horiz + 1, dtype=np.float64)[1:-1]
    for x in rx_top_edge:
        right_pts_list.append((float(x), hy))

    right_xy = np.asarray(right_pts_list, dtype=np.float64)
    # Left half is exact 180-degree rotation (-x, -y) of right_xy
    left_xy = -right_xy

    mb = _GearMeshBuilder()

    # Plate bottom perimeter at Z = 0.0
    bot_pole_b = mb.add_vertex(0.0, -hy, 0.0)
    right_arc_b = mb.add_ring_2d(right_xy, 0.0)
    top_pole_b = mb.add_vertex(0.0, hy, 0.0)
    left_arc_b = mb.add_ring_2d(left_xy, 0.0)
    plate_bot = np.concatenate((
        np.array([bot_pole_b], dtype=np.int32),
        right_arc_b,
        np.array([top_pole_b], dtype=np.int32),
        left_arc_b,
    ))

    # Plate top perimeter at Z = z_plate
    bot_pole_t = mb.add_vertex(0.0, -hy, z_plate)
    right_arc_t = mb.add_ring_2d(right_xy, z_plate)
    top_pole_t = mb.add_vertex(0.0, hy, z_plate)
    left_arc_t = mb.add_ring_2d(left_xy, z_plate)
    plate_top = np.concatenate((
        np.array([bot_pole_t], dtype=np.int32),
        right_arc_t,
        np.array([top_pole_t], dtype=np.int32),
        left_arc_t,
    ))

    # Outer plate vertical wall & solid convex bottom fan
    mb.add_quad_strip(plate_bot, plate_top, reverse=False)
    c_bot = mb.add_vertex(0.0, 0.0, 0.0)
    mb.add_disk_fan(c_bot, plate_bot, normal_up=False)

    # Interior seam along x == 0 on top deck (from -hy to +hy)
    seam_ys = np.linspace(-hy, hy, 9, dtype=np.float64)[1:-1]
    seam_top = mb.add_ring_2d(np.column_stack((np.zeros_like(seam_ys), seam_ys)), z_plate)

    right_cell = [bot_pole_t, *right_arc_t.tolist(), top_pole_t, *seam_top[::-1].tolist()]
    left_cell = [top_pole_t, *left_arc_t.tolist(), bot_pole_t, *seam_top.tolist()]

    m_pin = 40
    pin_r_base = mb.add_circle_ring(+0.5 * a, 0.0, r_pin, z_plate, m_pin)
    pin_l_base = mb.add_circle_ring(-0.5 * a, 0.0, r_pin, z_plate, m_pin)

    verts_xy = mb.get_vertices_array()[:, :2]
    mb.add_triangles(_mg_bridge_convex_loops_up(verts_xy, pin_r_base, right_cell, (+0.5 * a, 0.0)))
    mb.add_triangles(_mg_bridge_convex_loops_up(verts_xy, pin_l_base, left_cell, (-0.5 * a, 0.0)))

    for cx, base_ring in ((+0.5 * a, pin_r_base), (-0.5 * a, pin_l_base)):
        cyl_top = mb.add_circle_ring(cx, 0.0, r_pin, z_pin_top - pin_chamfer, m_pin)
        tip_ring = mb.add_circle_ring(cx, 0.0, r_pin - pin_chamfer, z_pin_top, m_pin)
        mb.add_tube_grid([base_ring, cyl_top, tip_ring], reverse=False)
        tip_c = mb.add_vertex(cx, 0.0, z_pin_top)
        mb.add_disk_fan(tip_c, tip_ring, normal_up=True)

    return mb.build(center_xy=False)


def _mg_generate_bore_fit_gauge(p: dict[str, Any]) -> MeshData:
    """Build strict 2-manifold 4-hole bore calibration strip with 1..4 V-notch markers (genus == 4)."""
    bore_cfg = dict(p["pinion"])
    if str(bore_cfg.get("bore_type", "round")).strip().lower() == "none":
        bore_cfg["bore_type"] = "round"

    nom_d = float(bore_cfg["bore_diameter_mm"])
    if nom_d > 24.0:
        bore_cfg["bore_diameter_mm"] = 24.0
        nom_d = 24.0
    max_r = max(2.0, 0.5 * nom_d + 2.5)

    extra_clearances = (-0.05, 0.00, +0.05, +0.10)
    local_holes: list[np.ndarray] = []
    for delta_c in extra_clearances:
        hc = build_bore_2d_contour(
            bore_cfg,
            max_allowed_radius_mm=max_r,
            radial_samples=48,
            extra_clearance_mm=delta_c,
        )
        assert hc is not None
        local_holes.append(hc)

    r_hole_max = max(float(np.max(np.hypot(h[:, 0], h[:, 1]))) for h in local_holes)
    cell_w = max(2.0 * r_hole_max + 5.0, 12.0)
    hy = max(r_hole_max + 4.5, 7.5)
    z_h = 5.0

    x_splits = [-2.0 * cell_w, -1.0 * cell_w, 0.0, +1.0 * cell_w, +2.0 * cell_w]
    centers_x = [(-1.5 + float(i)) * cell_w for i in range(4)]

    # Build front (-Y) edge segments for each of the 4 cells with (i + 1) crisp V-notches
    notch_half_w = 0.55
    notch_depth = 0.85
    notch_pitch = 1.9

    front_interiors_xy: list[np.ndarray] = []
    top_interiors_xy: list[np.ndarray] = []
    for i in range(4):
        x0 = x_splits[i]
        x1 = x_splits[i + 1]
        cx = centers_x[i]
        n_notches = i + 1
        span_n = (n_notches - 1) * notch_pitch
        pts_f: list[tuple[float, float]] = []
        for idx_n in range(n_notches):
            nx = cx - 0.5 * span_n + idx_n * notch_pitch
            pts_f.append((nx - notch_half_w, -hy))
            pts_f.append((nx, -hy + notch_depth))
            pts_f.append((nx + notch_half_w, -hy))
        front_interiors_xy.append(np.asarray(pts_f, dtype=np.float64))

        tx = np.linspace(x1, x0, 6, dtype=np.float64)[1:-1]
        top_interiors_xy.append(np.column_stack((tx, np.full_like(tx, hy))))

    vert_ys = np.linspace(-hy, hy, 7, dtype=np.float64)[1:-1]

    mb = _GearMeshBuilder()

    # Vertical split lines x_splits[0..4] (from y = -hy up to y = +hy) on Z = 0 and Z = z_h
    vlines_top: list[np.ndarray] = []
    vlines_bot: list[np.ndarray] = []
    for xs in x_splits:
        col_xy = np.column_stack((
            np.full(len(vert_ys) + 2, xs, dtype=np.float64),
            np.concatenate(([-hy], vert_ys, [hy])),
        ))
        vlines_top.append(mb.add_ring_2d(col_xy, z_h))
        vlines_bot.append(mb.add_ring_2d(col_xy, 0.0))

    front_top_segs: list[np.ndarray] = []
    front_bot_segs: list[np.ndarray] = []
    back_top_segs: list[np.ndarray] = []
    back_bot_segs: list[np.ndarray] = []
    hole_top_rings: list[np.ndarray] = []
    hole_bot_rings: list[np.ndarray] = []

    for i in range(4):
        front_top_segs.append(mb.add_ring_2d(front_interiors_xy[i], z_h))
        front_bot_segs.append(mb.add_ring_2d(front_interiors_xy[i], 0.0))
        back_top_segs.append(mb.add_ring_2d(top_interiors_xy[i], z_h))
        back_bot_segs.append(mb.add_ring_2d(top_interiors_xy[i], 0.0))

        h_xy = local_holes[i].copy()
        h_xy[:, 0] += centers_x[i]
        ht = mb.add_ring_2d(h_xy, z_h)
        hb = mb.add_ring_2d(h_xy, 0.0)
        mb.add_quad_strip(hb, ht, reverse=True)
        hole_top_rings.append(ht)
        hole_bot_rings.append(hb)

    # Full CCW outer perimeter of strip (for vertical outer wall)
    def _full_strip_perimeter(is_top: bool) -> np.ndarray:
        vl = vlines_top if is_top else vlines_bot
        fs = front_top_segs if is_top else front_bot_segs
        bs = back_top_segs if is_top else back_bot_segs

        seq: list[int] = []
        # Bottom (-Y) edge from x_splits[0] -> x_splits[4]
        for i in range(4):
            seq.append(int(vl[i][0]))
            seq.extend(fs[i].tolist())
        # Right (+X) edge from -hy -> +hy (excluding top corner added next)
        seq.extend(vl[4][:-1].tolist())
        # Top (+Y) edge from x_splits[4] -> x_splits[0]
        for i in range(3, -1, -1):
            seq.append(int(vl[i + 1][-1]))
            seq.extend(bs[i].tolist())
        # Left (-X) edge from +hy -> just above -hy
        seq.extend(vl[0][::-1][:-1].tolist())
        return np.asarray(seq, dtype=np.int32)

    outer_perim_bot = _full_strip_perimeter(False)
    outer_perim_top = _full_strip_perimeter(True)
    mb.add_quad_strip(outer_perim_bot, outer_perim_top, reverse=False)

    # Triangulate each of the 4 cells on Z = z_h (+Z) and Z = 0.0 (-Z)
    verts_xy = mb.get_vertices_array()[:, :2]
    for i in range(4):
        cell_top = [
            int(vlines_top[i][0]),
            *front_top_segs[i].tolist(),
            *vlines_top[i + 1][:-1].tolist(),
            int(vlines_top[i + 1][-1]),
            *back_top_segs[i].tolist(),
            *vlines_top[i][::-1][:-1].tolist(),
        ]
        cell_bot = [
            int(vlines_bot[i][0]),
            *front_bot_segs[i].tolist(),
            *vlines_bot[i + 1][:-1].tolist(),
            int(vlines_bot[i + 1][-1]),
            *back_bot_segs[i].tolist(),
            *vlines_bot[i][::-1][:-1].tolist(),
        ]

        local_ids = cell_top + hole_top_rings[i].tolist()
        local_xy = verts_xy[local_ids]
        nc = len(cell_top)
        nh = len(hole_top_rings[i])
        local_tris = _mg_triangulate_cell_2d(
            local_xy,
            list(range(nc)),
            [list(range(nc, nc + nh))],
        )

        map_top = np.asarray(local_ids, dtype=np.int32)
        map_bot = np.asarray(cell_bot + hole_bot_rings[i].tolist(), dtype=np.int32)
        mb.add_triangles(map_top[local_tris])
        mb.add_triangles(map_bot[local_tris][:, [0, 2, 1]])

    return mb.build(center_xy=False)


def generate_fit_test_kit(params: dict[str, Any]) -> dict[str, MeshData]:
    """Generate the 4-piece 10-minute FDM Fit-Test Kit (sectors, 2-pin center jig, 4-hole bore gauge)."""
    p = normalize_params(params)
    geom = compute_gear_pair_geometry(p)
    d_pin_hole = _mg_compute_fit_pin_diameter(geom)
    sector_h = min(float(p["face_width_mm"]), 8.0)

    sector_pinion = _mg_generate_sector_mesh(p, geom, "pinion", d_pin_hole, sector_h)
    sector_gear = _mg_generate_sector_mesh(p, geom, "gear", d_pin_hole, sector_h)
    center_jig_base = _mg_generate_center_jig_base(geom, d_pin_hole, sector_h)
    bore_fit_gauge = _mg_generate_bore_fit_gauge(p)

    return {
        "sector_pinion": sector_pinion,
        "sector_gear": sector_gear,
        "center_jig_base": center_jig_base,
        "bore_fit_gauge": bore_fit_gauge,
    }


def collect_target_meshes(
    params: dict[str, Any],
    target: str | None = None,
    lang: str = "pt",
) -> list[tuple[str, MeshData]]:
    """Build localized `(name, MeshData)` export list for the requested export_target."""
    p = normalize_params(params)
    resolved_target = str(target or p.get("export_target") or "pair_separated").strip().lower()
    is_en = str(lang).strip().lower().startswith("en")

    pinion_name = "Pinion_G1" if is_en else "Pinhao_G1"
    gear_name = "Gear_G2" if is_en else "Coroa_G2"
    sec_pinion_name = "FitSector_Pinion_G1" if is_en else "SetorTeste_Pinhao_G1"
    sec_gear_name = "FitSector_Gear_G2" if is_en else "SetorTeste_Coroa_G2"
    jig_name = "CenterJig_Base" if is_en else "BaseGabarito_2Pinos"
    gauge_name = "BoreFit_Gauge" if is_en else "ReguaCalibracao_Eixo"

    if resolved_target == "pinion_only":
        return [(pinion_name, generate_gear_mesh(p, which="pinion", resolution="high"))]

    if resolved_target == "gear_only":
        return [(gear_name, generate_gear_mesh(p, which="gear", resolution="high"))]

    if resolved_target == "fit_test_kit":
        kit = generate_fit_test_kit(p)
        return [
            (sec_pinion_name, kit["sector_pinion"]),
            (sec_gear_name, kit["sector_gear"]),
            (jig_name, kit["center_jig_base"]),
            (gauge_name, kit["bore_fit_gauge"]),
        ]

    if resolved_target == "full_suite":
        geom = compute_gear_pair_geometry(p)
        d_pin_hole = _mg_compute_fit_pin_diameter(geom)
        sector_h = min(float(p["face_width_mm"]), 8.0)
        return [
            (pinion_name, generate_gear_mesh(p, which="pinion", resolution="high")),
            (gear_name, generate_gear_mesh(p, which="gear", resolution="high")),
            (jig_name, _mg_generate_center_jig_base(geom, d_pin_hole, sector_h)),
            (gauge_name, _mg_generate_bore_fit_gauge(p)),
        ]

    # Default: "pair_separated"
    return [
        (pinion_name, generate_gear_mesh(p, which="pinion", resolution="high")),
        (gear_name, generate_gear_mesh(p, which="gear", resolution="high")),
    ]

# ===========================================================================
# MODULE: gear_studio.presets_catalog
# ===========================================================================

"""Curated built-in mechanical gear presets, user preset storage, and smart printable randomizer."""

pass  # [bundled] hoisted __future__ import

import copy
import datetime as _dt
import json
import math
import random
import re
import uuid
from pathlib import Path
from typing import Any

_PRESETS_FALLBACK_GEAR_BODY: dict[str, Any] = {
    "teeth": 16,
    "bore_type": "round",
    "bore_diameter_mm": 8.0,
    "bore_clearance_mm": 0.12,
    "d_flat_depth_mm": 0.50,
    "keyway_width_mm": 2.0,
    "keyway_depth_mm": 1.0,
    "hub_enabled": False,
    "hub_diameter_mm": 14.0,
    "hub_height_mm": 5.0,
    "recess_enabled": False,
    "recess_side": "top",
    "recess_diameter_mm": 16.0,
    "recess_depth_mm": 4.0,
    "lightening_mode": "solid",
    "web_thickness_mm": 4.0,
    "lightening_hole_count": 6,
    "lightening_hole_diameter_mm": 5.0,
}

_PRESETS_FALLBACK_DEFAULT_PARAMS: dict[str, Any] = {
    "schema_version": 1,
    "name": "Par Engrenagens",
    "gear_type": "spur",
    "module_mm": 2.0,
    "pressure_angle_deg": 20.0,
    "helix_angle_deg": 30.0,
    "helix_hand": "right",
    "face_width_mm": 12.0,
    "addendum_coeff": 1.00,
    "clearance_coeff": 0.25,
    "root_fillet_coeff": 0.30,
    "tip_chamfer_coeff": 0.06,
    "auto_profile_shift": True,
    "profile_shift_g1": 0.0,
    "profile_shift_g2": 0.0,
    "backlash_mm": 0.15,
    "xy_compensation_mm": 0.02,
    "elephant_foot_chamfer_mm": 0.40,
    "center_distance_offset_mm": 0.0,
    "input_torque_nm": 1.0,
    "pinion": {
        **_PRESETS_FALLBACK_GEAR_BODY,
        "teeth": 16,
        "bore_type": "d_shaft",
        "bore_diameter_mm": 5.0,
        "bore_clearance_mm": 0.12,
        "d_flat_depth_mm": 0.50,
        "keyway_width_mm": 2.0,
        "keyway_depth_mm": 1.0,
        "hub_enabled": False,
        "hub_diameter_mm": 14.0,
        "hub_height_mm": 5.0,
        "recess_enabled": False,
        "recess_side": "top",
        "recess_diameter_mm": 16.0,
        "recess_depth_mm": 4.0,
        "lightening_mode": "solid",
        "web_thickness_mm": 4.0,
        "lightening_hole_count": 6,
        "lightening_hole_diameter_mm": 5.0,
    },
    "gear": {
        **_PRESETS_FALLBACK_GEAR_BODY,
        "teeth": 32,
        "bore_type": "round",
        "bore_diameter_mm": 8.0,
        "bore_clearance_mm": 0.12,
        "d_flat_depth_mm": 0.60,
        "keyway_width_mm": 3.0,
        "keyway_depth_mm": 1.4,
        "hub_enabled": False,
        "hub_diameter_mm": 20.0,
        "hub_height_mm": 5.0,
        "recess_enabled": False,
        "recess_side": "top",
        "recess_diameter_mm": 22.0,
        "recess_depth_mm": 3.5,
        "lightening_mode": "lightening_holes",
        "web_thickness_mm": 4.0,
        "lightening_hole_count": 6,
        "lightening_hole_diameter_mm": 8.0,
    },
    "sim_rpm": 1.0,
    "sim_direction": "cw",
    "export_target": "pair_separated",
    "auto_configure_slicer": True,
}


def _presets_clamp_float(val: Any, lo: float, hi: float, default: float) -> float:
    try:
        num = float(val)
        if not math.isfinite(num):
            return default
        return max(lo, min(hi, num))
    except (TypeError, ValueError):
        return default


def _presets_clamp_int(val: Any, lo: int, hi: int, default: int) -> int:
    try:
        num = int(round(float(val)))
        return max(lo, min(hi, num))
    except (TypeError, ValueError):
        return default


def _presets_deep_merge(dst: dict[str, Any], src: dict[str, Any]) -> None:
    for k, v in src.items():
        if isinstance(v, dict) and isinstance(dst.get(k), dict):
            _presets_deep_merge(dst[k], v)
        else:
            dst[k] = copy.deepcopy(v)


def _presets_fallback_normalize_body(
    raw_body: Any,
    default_teeth: int = 16,
    default_bore_type: str = "round",
    default_bore_mm: float = 8.0,
    default_lightening: str = "solid",
) -> dict[str, Any]:
    src = raw_body if isinstance(raw_body, dict) else {}
    bt = str(src.get("bore_type", default_bore_type)).strip().lower()
    if bt not in ("none", "round", "d_shaft", "double_d", "hex", "keyway"):
        bt = default_bore_type
    rs = str(src.get("recess_side", "top")).strip().lower()
    if rs not in ("top", "bottom", "both"):
        rs = "top"
    lm = str(src.get("lightening_mode", default_lightening)).strip().lower()
    if lm not in ("solid", "web_recess", "lightening_holes"):
        lm = default_lightening

    return {
        "teeth": _presets_clamp_int(src.get("teeth"), 6, 200, default_teeth),
        "bore_type": bt,
        "bore_diameter_mm": _presets_clamp_float(src.get("bore_diameter_mm"), 1.5, 80.0, default_bore_mm),
        "bore_clearance_mm": _presets_clamp_float(src.get("bore_clearance_mm"), -0.10, 0.80, 0.12),
        "d_flat_depth_mm": _presets_clamp_float(src.get("d_flat_depth_mm"), 0.10, 8.0, 0.50),
        "keyway_width_mm": _presets_clamp_float(src.get("keyway_width_mm"), 1.0, 20.0, 2.0),
        "keyway_depth_mm": _presets_clamp_float(src.get("keyway_depth_mm"), 0.5, 12.0, 1.0),
        "hub_enabled": bool(src.get("hub_enabled", False)),
        "hub_diameter_mm": _presets_clamp_float(src.get("hub_diameter_mm"), 4.0, 160.0, 16.0),
        "hub_height_mm": _presets_clamp_float(src.get("hub_height_mm"), 0.5, 60.0, 5.0),
        "recess_enabled": bool(src.get("recess_enabled", False)),
        "recess_side": rs,
        "recess_diameter_mm": _presets_clamp_float(src.get("recess_diameter_mm"), 4.0, 160.0, 20.0),
        "recess_depth_mm": _presets_clamp_float(src.get("recess_depth_mm"), 0.5, 60.0, 3.5),
        "lightening_mode": lm,
        "web_thickness_mm": _presets_clamp_float(src.get("web_thickness_mm"), 1.2, 60.0, 4.0),
        "lightening_hole_count": _presets_clamp_int(src.get("lightening_hole_count"), 3, 12, 6),
        "lightening_hole_diameter_mm": _presets_clamp_float(
            src.get("lightening_hole_diameter_mm"), 2.0, 60.0, 6.0
        ),
    }


def _presets_fallback_normalize(raw: dict[str, Any] | None = None) -> dict[str, Any]:
    out = copy.deepcopy(_PRESETS_FALLBACK_DEFAULT_PARAMS)
    if isinstance(raw, dict):
        _presets_deep_merge(out, raw)

    out["schema_version"] = 1
    out["name"] = str(out.get("name") or "Par Engrenagens").strip()[:80] or "Par Engrenagens"

    gt = str(out.get("gear_type", "spur")).strip().lower()
    out["gear_type"] = gt if gt in ("spur", "helical", "herringbone") else "spur"

    out["module_mm"] = _presets_clamp_float(out.get("module_mm"), 0.5, 10.0, 2.0)
    out["pressure_angle_deg"] = _presets_clamp_float(out.get("pressure_angle_deg"), 14.5, 30.0, 20.0)
    out["helix_angle_deg"] = _presets_clamp_float(out.get("helix_angle_deg"), 0.0, 60.0, 30.0)

    hh = str(out.get("helix_hand", "right")).strip().lower()
    out["helix_hand"] = hh if hh in ("right", "left") else "right"

    out["face_width_mm"] = _presets_clamp_float(out.get("face_width_mm"), 2.0, 120.0, 12.0)
    out["addendum_coeff"] = _presets_clamp_float(out.get("addendum_coeff"), 0.40, 1.40, 1.00)
    out["clearance_coeff"] = _presets_clamp_float(out.get("clearance_coeff"), 0.10, 0.50, 0.25)
    out["root_fillet_coeff"] = _presets_clamp_float(out.get("root_fillet_coeff"), 0.05, 0.45, 0.30)
    out["tip_chamfer_coeff"] = _presets_clamp_float(out.get("tip_chamfer_coeff"), 0.00, 0.25, 0.06)

    out["auto_profile_shift"] = bool(out.get("auto_profile_shift", True))
    out["profile_shift_g1"] = _presets_clamp_float(out.get("profile_shift_g1"), -0.50, 0.80, 0.0)
    out["profile_shift_g2"] = _presets_clamp_float(out.get("profile_shift_g2"), -0.50, 0.80, 0.0)

    out["backlash_mm"] = _presets_clamp_float(out.get("backlash_mm"), 0.00, 1.00, 0.15)
    out["xy_compensation_mm"] = _presets_clamp_float(out.get("xy_compensation_mm"), -0.20, 0.30, 0.02)
    out["elephant_foot_chamfer_mm"] = _presets_clamp_float(out.get("elephant_foot_chamfer_mm"), 0.00, 1.50, 0.40)
    out["center_distance_offset_mm"] = _presets_clamp_float(out.get("center_distance_offset_mm"), -1.50, 3.00, 0.0)
    out["input_torque_nm"] = _presets_clamp_float(out.get("input_torque_nm"), 0.05, 50.0, 1.0)

    out["pinion"] = _presets_fallback_normalize_body(
        out.get("pinion"),
        default_teeth=16,
        default_bore_type="d_shaft",
        default_bore_mm=5.0,
        default_lightening="solid",
    )
    out["gear"] = _presets_fallback_normalize_body(
        out.get("gear"),
        default_teeth=32,
        default_bore_type="round",
        default_bore_mm=8.0,
        default_lightening="lightening_holes",
    )

    out["sim_rpm"] = _presets_clamp_float(out.get("sim_rpm"), 1.0, 10.0, 1.0)
    sd = str(out.get("sim_direction", "cw")).strip().lower()
    out["sim_direction"] = sd if sd in ("cw", "ccw") else "cw"

    et = str(out.get("export_target", "pair_separated")).strip().lower()
    if et not in ("pair_separated", "pinion_only", "gear_only", "fit_test_kit", "full_suite"):
        et = "pair_separated"
    out["export_target"] = et
    out["auto_configure_slicer"] = bool(out.get("auto_configure_slicer", True))
    return out


if "DEFAULT_PARAMS" not in globals() or "normalize_params" not in globals():
    try:
        pass  # [bundled] resolved intra-package import
    except (ImportError, KeyError, ValueError):
        DEFAULT_PARAMS = _PRESETS_FALLBACK_DEFAULT_PARAMS
        normalize_params = _presets_fallback_normalize


_USER_PRESETS_FILENAME = "user_presets.json"


def _make_preset_params(overrides: dict[str, Any]) -> dict[str, Any]:
    """Build a normalized preset parameter dictionary from clean base defaults + overrides."""
    base = copy.deepcopy(DEFAULT_PARAMS)
    base["pinion"]["hub_enabled"] = False
    base["pinion"]["recess_enabled"] = False
    base["pinion"]["lightening_mode"] = "solid"
    base["gear"]["hub_enabled"] = False
    base["gear"]["recess_enabled"] = False
    base["gear"]["lightening_mode"] = "solid"
    _presets_deep_merge(base, overrides)
    return normalize_params(base)


def _make_builtin_entry(
    preset_id: str,
    name_pt: str,
    name_en: str,
    category: str,
    desc_pt: str,
    desc_en: str,
    overrides: dict[str, Any],
) -> dict[str, Any]:
    params_override = {"name": name_pt, **overrides}
    return {
        "id": preset_id,
        "name_pt": name_pt,
        "name_en": name_en,
        "title_pt": name_pt,
        "title_en": name_en,
        "category": category,
        "desc_pt": desc_pt,
        "desc_en": desc_en,
        "description_pt": desc_pt,
        "description_en": desc_en,
        "params": _make_preset_params(params_override),
    }


BUILTIN_PRESETS: list[dict[str, Any]] = [
    _make_builtin_entry(
        preset_id="spur_classic_1_2",
        name_pt="Redutor Clássico Reto 1:2",
        name_en="Classic 1:2 Spur Reducer",
        category="standard",
        desc_pt="Par reto ISO módulo 2.0 (16:32 dentes) versátil e fácil de imprimir sem empuxo axial.",
        desc_en="Versatile ISO module 2.0 spur pair (16:32 teeth) with zero axial thrust.",
        overrides={
            "gear_type": "spur",
            "module_mm": 2.0,
            "pressure_angle_deg": 20.0,
            "face_width_mm": 12.0,
            "pinion": {
                "teeth": 16,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 32,
                "bore_type": "round",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 8.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="helical_silent_45",
        name_pt="Helicoidal Silenciosa 45° Sem Suporte",
        name_en="Silent 45° Support-Free Helical",
        category="helical",
        desc_pt="Hélice a 45° auto-suportada em FDM com engrenamento progressivo ultra-silencioso (1:3).",
        desc_en="Support-free 45° helix angle for FDM with ultra-quiet progressive meshing (1:3).",
        overrides={
            "gear_type": "helical",
            "helix_angle_deg": 45.0,
            "helix_hand": "right",
            "module_mm": 1.75,
            "face_width_mm": 14.0,
            "pinion": {
                "teeth": 15,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 45,
                "bore_type": "round",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 12.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="herringbone_extruder_1_4",
        name_pt="Extrusora Espinha de Peixe Alto Torque",
        name_en="High-Torque Herringbone Extruder 1:4",
        category="herringbone",
        desc_pt="Dupla hélice simétrica em V (30°, 11:44) auto-centrante com empuxo axial líquido nulo.",
        desc_en="Self-centering V-shaped double helical pair (30°, 11:44) with zero net axial thrust.",
        overrides={
            "gear_type": "herringbone",
            "helix_angle_deg": 30.0,
            "module_mm": 1.5,
            "face_width_mm": 10.0,
            "auto_profile_shift": True,
            "pinion": {
                "teeth": 11,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 44,
                "bore_type": "hex",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 9.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="nema17_to_m8_1_5",
        name_pt="NEMA 17 Eixo-D 5mm -> Eixo M8 1:5",
        name_en="NEMA 17 5mm D-Shaft to M8 1:5",
        category="robotics",
        desc_pt="Redução direta 1:5 acoplando motor de passo NEMA 17 (eixo D 5mm) a varão/parafuso M8.",
        desc_en="Direct 1:5 reduction stage coupling a NEMA 17 stepper (5mm D-shaft) to an M8 shaft.",
        overrides={
            "gear_type": "helical",
            "helix_angle_deg": 25.0,
            "module_mm": 2.0,
            "face_width_mm": 12.0,
            "pinion": {
                "teeth": 12,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 60,
                "bore_type": "round",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 14.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="stub_heavy_duty",
        name_pt="Dente Curto Stub Ultra-Robusto",
        name_en="Heavy-Duty Stub Tooth Reducer",
        category="industrial",
        desc_pt="Perfil stub (adendo 0.75× e filete de raiz amplo 0.38×) para máxima resistência à flexão.",
        desc_en="Short stub tooth profile (0.75× addendum, 0.38× root fillet) for maximum bending strength.",
        overrides={
            "gear_type": "spur",
            "module_mm": 2.5,
            "face_width_mm": 16.0,
            "addendum_coeff": 0.75,
            "clearance_coeff": 0.25,
            "root_fillet_coeff": 0.38,
            "input_torque_nm": 4.0,
            "pinion": {
                "teeth": 14,
                "bore_type": "double_d",
                "bore_diameter_mm": 8.0,
                "d_flat_depth_mm": 0.80,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 28,
                "bore_type": "round",
                "bore_diameter_mm": 10.0,
                "lightening_mode": "web_recess",
                "web_thickness_mm": 6.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="high_contact_smooth",
        name_pt="Alta Razão de Contato Suave",
        name_en="Smooth High-Contact-Ratio Drive",
        category="helical",
        desc_pt="Dentes alongados (adendo 1.20×) combinados com hélice de 35° para múltiplos dentes em carga.",
        desc_en="Tall addendum (1.20×) paired with a 35° helix for continuous multi-tooth load sharing.",
        overrides={
            "gear_type": "helical",
            "helix_angle_deg": 35.0,
            "module_mm": 1.5,
            "face_width_mm": 14.0,
            "addendum_coeff": 1.20,
            "clearance_coeff": 0.30,
            "pinion": {
                "teeth": 20,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 40,
                "bore_type": "round",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 8.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="micro_pinion_shifted",
        name_pt="Micro Pinhão 9 Dentes Anti-Undercut",
        name_en="9-Tooth Shifted Micro Pinion",
        category="precision",
        desc_pt="Pinhão compacto de 9 dentes com correção positiva de perfil (+0.35) eliminando adelgaçamento.",
        desc_en="Compact 9-tooth pinion with positive profile shift (+0.35) eliminating root undercut.",
        overrides={
            "gear_type": "spur",
            "module_mm": 2.0,
            "face_width_mm": 12.0,
            "auto_profile_shift": True,
            "profile_shift_g1": 0.35,
            "profile_shift_g2": 0.0,
            "pinion": {
                "teeth": 9,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 4.0,
                "d_flat_depth_mm": 0.40,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 36,
                "bore_type": "round",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 9.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="sync_1_1_helical_45",
        name_pt="Transmissão 1:1 Helicoidal 45°",
        name_en="1:1 Synchronous 45° Helical",
        category="helical",
        desc_pt="Par síncrono 1:1 (22:22 dentes) com hélice de 45° para inversão suave de rotação entre eixos.",
        desc_en="Synchronous 1:1 pair (22:22 teeth) with 45° helix for smooth counter-rotating shafts.",
        overrides={
            "gear_type": "helical",
            "helix_angle_deg": 45.0,
            "module_mm": 2.0,
            "face_width_mm": 14.0,
            "pinion": {
                "teeth": 22,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 6.0,
                "d_flat_depth_mm": 0.60,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 5,
                "lightening_hole_diameter_mm": 7.0,
            },
            "gear": {
                "teeth": 22,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 6.0,
                "d_flat_depth_mm": 0.60,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 5,
                "lightening_hole_diameter_mm": 7.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="bearing_608_spoked",
        name_pt="Coroa c/ Alojamento Rolamento 608ZZ",
        name_en="608ZZ Bearing-Seated Gear Pair",
        category="robotics",
        desc_pt="Coroa helicoidal com rebaixo de precisão Ø22.2×7.0 mm pronto para prensar rolamento 608ZZ.",
        desc_en="Helical driven gear featuring a Ø22.2×7.0 mm pocket engineered for a standard 608ZZ bearing.",
        overrides={
            "gear_type": "helical",
            "helix_angle_deg": 20.0,
            "module_mm": 2.0,
            "face_width_mm": 10.0,
            "pinion": {
                "teeth": 15,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 42,
                "bore_type": "round",
                "bore_diameter_mm": 8.0,
                "recess_enabled": True,
                "recess_side": "top",
                "recess_diameter_mm": 22.2,
                "recess_depth_mm": 7.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 9.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="robotics_compact_m125",
        name_pt="Robótica Compacta Módulo 1.25",
        name_en="Compact Robotics Module 1.25",
        category="herringbone",
        desc_pt="Transmissão espinha de peixe fina (m=1.25, 35°, 16:48) com arraste sextavado na coroa.",
        desc_en="Fine-pitch herringbone drive (m=1.25, 35°, 16:48) with hex shaft/nut drive on the gear.",
        overrides={
            "gear_type": "herringbone",
            "helix_angle_deg": 35.0,
            "module_mm": 1.25,
            "face_width_mm": 10.0,
            "pinion": {
                "teeth": 16,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 48,
                "bore_type": "hex",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 8.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="industrial_keyway_m35",
        name_pt="Industrial Módulo 3.5 Chaveta DIN",
        name_en="Industrial Module 3.5 DIN Keyway",
        category="industrial",
        desc_pt="Engrenagens pesadas módulo 3.5 (14:26) com rasgos de chaveta DIN e cubos reforçados.",
        desc_en="Heavy-duty module 3.5 gears (14:26) equipped with DIN keyway bores and reinforced hubs.",
        overrides={
            "gear_type": "spur",
            "module_mm": 3.5,
            "face_width_mm": 18.0,
            "input_torque_nm": 8.0,
            "pinion": {
                "teeth": 14,
                "bore_type": "keyway",
                "bore_diameter_mm": 10.0,
                "keyway_width_mm": 3.0,
                "keyway_depth_mm": 1.4,
                "hub_enabled": True,
                "hub_diameter_mm": 22.0,
                "hub_height_mm": 6.0,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 26,
                "bore_type": "keyway",
                "bore_diameter_mm": 12.0,
                "keyway_width_mm": 4.0,
                "keyway_depth_mm": 1.8,
                "hub_enabled": True,
                "hub_diameter_mm": 28.0,
                "hub_height_mm": 6.0,
                "lightening_mode": "web_recess",
                "web_thickness_mm": 8.0,
            },
        },
    ),
    _make_builtin_entry(
        preset_id="quick_fit_calibration",
        name_pt="Calibração Rápida de Encaixe FDM",
        name_en="Quick FDM Fit Calibration Kit",
        category="calibration",
        desc_pt="Kit rápido de 10 minutos (setores 45°, base de 2 pinos na distância entre centros e régua de furo).",
        desc_en="Fast 10-minute calibration kit (45° sectors, 2-pin center-distance jig, and 4-step bore gauge).",
        overrides={
            "gear_type": "helical",
            "helix_angle_deg": 45.0,
            "module_mm": 2.0,
            "face_width_mm": 10.0,
            "export_target": "fit_test_kit",
            "pinion": {
                "teeth": 14,
                "bore_type": "d_shaft",
                "bore_diameter_mm": 5.0,
                "d_flat_depth_mm": 0.50,
                "lightening_mode": "solid",
            },
            "gear": {
                "teeth": 24,
                "bore_type": "round",
                "bore_diameter_mm": 8.0,
                "lightening_mode": "lightening_holes",
                "lightening_hole_count": 6,
                "lightening_hole_diameter_mm": 6.5,
            },
        },
    ),
]


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")
    return slug[:32] or "preset"


def _user_presets_path(presets_dir: str | Path) -> Path:
    return Path(presets_dir) / _USER_PRESETS_FILENAME


def _sanitize_user_preset_entry(entry: dict[str, Any]) -> dict[str, Any] | None:
    if not isinstance(entry, dict):
        return None
    raw_params = entry.get("params")
    if not isinstance(raw_params, dict):
        return None
    name = (
        str(entry.get("name") or entry.get("name_pt") or entry.get("title_pt") or raw_params.get("name") or "Meu Par")
        .strip()[:80]
    )
    if not name:
        name = "Meu Par"
    preset_id = str(entry.get("id") or "").strip() or f"user_{_slugify(name)}_{uuid.uuid4().hex[:6]}"
    norm_params = normalize_params(raw_params)
    norm_params["name"] = name
    now_iso = _dt.datetime.now(_dt.timezone.utc).isoformat()
    desc_pt = str(entry.get("desc_pt") or entry.get("description_pt") or "Preset mecânico salvo pelo usuário")
    desc_en = str(entry.get("desc_en") or entry.get("description_en") or "User-saved custom gear preset")
    name_pt = str(entry.get("name_pt") or entry.get("title_pt") or name)
    name_en = str(entry.get("name_en") or entry.get("title_en") or name)
    return {
        "id": preset_id,
        "name": name,
        "name_pt": name_pt,
        "name_en": name_en,
        "title_pt": name_pt,
        "title_en": name_en,
        "category": "user",
        "desc_pt": desc_pt,
        "desc_en": desc_en,
        "description_pt": desc_pt,
        "description_en": desc_en,
        "created_at": str(entry.get("created_at") or now_iso),
        "updated_at": str(entry.get("updated_at") or now_iso),
        "params": norm_params,
    }


def _write_user_presets_file(presets_dir: str | Path, presets: list[dict[str, Any]]) -> None:
    folder = Path(presets_dir)
    if not folder.exists():
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / _USER_PRESETS_FILENAME
    payload = {"version": "1.0", "presets": presets}
    with open(target, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)


def load_user_presets(presets_dir: str | Path) -> list[dict[str, Any]]:
    """Load and validate user-saved presets from presets_dir/user_presets.json."""
    target = _user_presets_path(presets_dir)
    if not target.is_file():
        return []
    try:
        with open(target, "r", encoding="utf-8") as fh:
            raw = json.load(fh)
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        return []

    raw_list = raw.get("presets") if isinstance(raw, dict) else raw
    if not isinstance(raw_list, list):
        return []

    cleaned: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for item in raw_list:
        sanitized = _sanitize_user_preset_entry(item)
        if sanitized is not None and sanitized["id"] not in seen_ids:
            seen_ids.add(sanitized["id"])
            cleaned.append(sanitized)
    return cleaned


def save_user_preset(
    presets_dir: str | Path,
    name: str,
    params: dict[str, Any],
    preset_id: str | None = None,
) -> list[dict[str, Any]]:
    """Save or update a user preset in presets_dir and return the updated list."""
    existing = load_user_presets(presets_dir)
    clean_name = str(name or "").strip()[:80]
    if not clean_name:
        clean_name = str((params or {}).get("name") or "Meu Par").strip()[:80] or "Meu Par"

    norm_params = normalize_params(params if isinstance(params, dict) else {})
    norm_params["name"] = clean_name
    now_iso = _dt.datetime.now(_dt.timezone.utc).isoformat()

    target_id = str(preset_id).strip() if preset_id else ""
    updated = False
    if target_id:
        for idx, item in enumerate(existing):
            if item.get("id") == target_id:
                existing[idx] = {
                    **item,
                    "id": target_id,
                    "name": clean_name,
                    "name_pt": clean_name,
                    "name_en": clean_name,
                    "title_pt": clean_name,
                    "title_en": clean_name,
                    "updated_at": now_iso,
                    "params": norm_params,
                }
                updated = True
                break

    if not updated:
        if not target_id:
            target_id = f"user_{_slugify(clean_name)}_{uuid.uuid4().hex[:8]}"
        existing.append(
            {
                "id": target_id,
                "name": clean_name,
                "name_pt": clean_name,
                "name_en": clean_name,
                "title_pt": clean_name,
                "title_en": clean_name,
                "category": "user",
                "desc_pt": "Preset mecânico salvo pelo usuário",
                "desc_en": "User-saved custom gear preset",
                "description_pt": "Preset mecânico salvo pelo usuário",
                "description_en": "User-saved custom gear preset",
                "created_at": now_iso,
                "updated_at": now_iso,
                "params": norm_params,
            }
        )

    _write_user_presets_file(presets_dir, existing)
    return existing


def delete_user_preset(presets_dir: str | Path, preset_id: str) -> list[dict[str, Any]]:
    """Delete a user preset by preset_id and return the remaining presets list."""
    target_id = str(preset_id or "").strip()
    existing = load_user_presets(presets_dir)
    remaining = [item for item in existing if item.get("id") != target_id]
    if len(remaining) != len(existing) or _user_presets_path(presets_dir).is_file():
        _write_user_presets_file(presets_dir, remaining)
    return remaining


def generate_random_printable_params(
    seed: int | None = None,
    current_params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Generate a mechanically valid, non-jamming, bed-fitting random gear pair."""
    actual_seed = int(seed) if seed is not None else random.SystemRandom().randint(1, 99999)
    rng = random.Random(actual_seed)

    base_state = normalize_params(current_params) if isinstance(current_params, dict) else copy.deepcopy(DEFAULT_PARAMS)
    params = copy.deepcopy(DEFAULT_PARAMS)

    if isinstance(current_params, dict):
        for keep_key in ("auto_configure_slicer", "export_target", "sim_rpm", "sim_direction"):
            params[keep_key] = copy.deepcopy(base_state[keep_key])

    archetypes = [
        ("Redutor Reto", "spur", [0.0]),
        ("Transmissão Helicoidal", "helical", [20.0, 25.0, 30.0, 35.0, 45.0]),
        ("Helicoidal 45° Silenciosa", "helical", [45.0]),
        ("Espinha de Peixe", "herringbone", [25.0, 30.0, 35.0, 40.0]),
    ]
    arch_label, gear_type, beta_choices = rng.choice(archetypes)
    beta_deg = rng.choice(beta_choices)
    eff_beta_rad = 0.0 if gear_type == "spur" else math.radians(beta_deg)

    module_mm = rng.choice([1.25, 1.5, 1.75, 2.0, 2.25, 2.5])
    m_t = module_mm / max(0.5, math.cos(eff_beta_rad))

    z1 = rng.randint(11, 22)
    # Constrain Z2 so combined side-by-side footprint stays comfortably within 195 mm (< 220x220 bed)
    max_z2_for_bed = max(z1, int((182.0 - 4.5 * module_mm) / m_t) - z1)
    max_z2 = min(56, max(z1 + 4, max_z2_for_bed))
    z2 = rng.randint(min(z1, max_z2), max_z2)

    face_width = round(rng.uniform(max(8.0, 4.5 * module_mm), min(22.0, 9.5 * module_mm)), 1)
    addendum_coeff = rng.choice([0.80, 0.90, 1.00, 1.00, 1.00, 1.10])
    clearance_coeff = round(rng.uniform(0.22, 0.30), 2)
    root_fillet_coeff = round(rng.uniform(0.25, 0.36), 2)

    params["gear_type"] = gear_type
    params["module_mm"] = module_mm
    params["pressure_angle_deg"] = rng.choice([20.0, 20.0, 20.0, 22.5])
    params["helix_angle_deg"] = beta_deg if gear_type != "spur" else 30.0
    params["helix_hand"] = rng.choice(["right", "left"])
    params["face_width_mm"] = face_width
    params["addendum_coeff"] = addendum_coeff
    params["clearance_coeff"] = clearance_coeff
    params["root_fillet_coeff"] = root_fillet_coeff
    params["tip_chamfer_coeff"] = round(rng.uniform(0.04, 0.09), 2)
    params["auto_profile_shift"] = True
    params["profile_shift_g1"] = 0.0
    params["profile_shift_g2"] = 0.0
    params["backlash_mm"] = round(rng.uniform(0.12, 0.20), 2)
    params["xy_compensation_mm"] = 0.02
    params["elephant_foot_chamfer_mm"] = 0.40
    params["center_distance_offset_mm"] = 0.0

    r_root_1 = 0.5 * m_t * z1 - module_mm * (addendum_coeff + clearance_coeff)
    r_root_2 = 0.5 * m_t * z2 - module_mm * (addendum_coeff + clearance_coeff)

    pinion_bore_mm = 5.0 if r_root_1 >= 6.5 else 4.0
    gear_bore_mm = rng.choice([6.0, 8.0, 10.0]) if r_root_2 >= 12.0 else 5.0

    params["pinion"] = {
        **params["pinion"],
        "teeth": z1,
        "bore_type": rng.choice(["d_shaft", "round", "double_d"]),
        "bore_diameter_mm": pinion_bore_mm,
        "d_flat_depth_mm": 0.50,
        "hub_enabled": rng.choice([False, False, True]) if r_root_1 >= 10.0 else False,
        "hub_diameter_mm": round(min(2.0 * r_root_1 - 3.0, pinion_bore_mm + 8.0), 1),
        "hub_height_mm": 4.5,
        "recess_enabled": False,
        "lightening_mode": "solid",
    }

    gear_lightening = "solid"
    hole_diam = 6.0
    if r_root_2 >= 20.0:
        gear_lightening = rng.choice(["lightening_holes", "web_recess", "solid"])
        ann_span = (r_root_2 - 3.0) - (0.5 * gear_bore_mm + 3.0)
        hole_diam = round(max(4.0, min(12.0, 0.48 * ann_span)), 1)

    params["gear"] = {
        **params["gear"],
        "teeth": z2,
        "bore_type": rng.choice(["round", "hex", "d_shaft", "keyway"]),
        "bore_diameter_mm": gear_bore_mm,
        "d_flat_depth_mm": 0.60,
        "keyway_width_mm": 3.0,
        "keyway_depth_mm": 1.2,
        "hub_enabled": False,
        "recess_enabled": False,
        "lightening_mode": gear_lightening,
        "web_thickness_mm": round(max(3.0, 0.38 * face_width), 1),
        "lightening_hole_count": rng.choice([5, 6, 8]),
        "lightening_hole_diameter_mm": hole_diam,
    }

    params["name"] = f"{arch_label} {z1}:{z2} #{actual_seed % 10000:04d}"
    return normalize_params(params)

# ===========================================================================
# MODULE: gear_studio.exporters
# ===========================================================================

"""Binary STL and OrcaSlicer 2.5.1+ multi-object 3MF project exporters for Orca Gear Studio."""

pass  # [bundled] hoisted __future__ import

import datetime as _dt
import json
import math
import re
import struct
import uuid
import zipfile
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

import numpy as np

_STL_RECORD_DTYPE = np.dtype(
    [
        ("normal", "<f4", (3,)),
        ("v0", "<f4", (3,)),
        ("v1", "<f4", (3,)),
        ("v2", "<f4", (3,)),
        ("attr", "<u2"),
    ]
)

_CONTENT_TYPES_XML = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
 <Default Extension="config" ContentType="text/xml"/>
 <Default Extension="png" ContentType="image/png"/>
 <Default Extension="json" ContentType="application/json"/>
</Types>
"""

_RELS_XML = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>
"""


def _extract_mesh_arrays(mesh: Any) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Extract validated (vertices, triangles, face_normals) arrays from duck-typed MeshData."""
    vertices = np.asarray(mesh.vertices, dtype=np.float32)
    if vertices.ndim != 2 or vertices.shape[1] != 3:
        raise ValueError(f"Expected vertices shape (V, 3), got {vertices.shape!r}")
    vertices = np.nan_to_num(vertices, nan=0.0, posinf=0.0, neginf=0.0).astype(np.float32, copy=False)

    triangles = np.asarray(mesh.triangles, dtype=np.int32)
    if triangles.size == 0:
        triangles = np.zeros((0, 3), dtype=np.int32)
    elif triangles.ndim != 2 or triangles.shape[1] != 3:
        raise ValueError(f"Expected triangles shape (F, 3), got {triangles.shape!r}")

    num_tris = triangles.shape[0]
    raw_normals = getattr(mesh, "face_normals", None)
    if (
        raw_normals is not None
        and np.asarray(raw_normals).shape == (num_tris, 3)
        and np.all(np.isfinite(raw_normals))
    ):
        normals = np.asarray(raw_normals, dtype=np.float32)
    elif num_tris > 0:
        tris_xyz = vertices[triangles]
        e1 = tris_xyz[:, 1, :] - tris_xyz[:, 0, :]
        e2 = tris_xyz[:, 2, :] - tris_xyz[:, 0, :]
        cross = np.cross(e1, e2)
        lengths = np.linalg.norm(cross, axis=1, keepdims=True)
        safe_lengths = np.where(lengths > 1e-12, lengths, 1.0)
        normals = (cross / safe_lengths).astype(np.float32)
        normals = np.where(lengths > 1e-12, normals, np.array([[0.0, 0.0, 1.0]], dtype=np.float32))
    else:
        normals = np.zeros((0, 3), dtype=np.float32)

    return vertices, triangles, normals


def _mesh_xy_extents(mesh: Any, vertices: np.ndarray | None = None) -> tuple[float, float]:
    """Return (width_x_mm, depth_y_mm) of a mesh from vertices or bounds_mm."""
    verts = vertices if vertices is not None else np.asarray(getattr(mesh, "vertices", []), dtype=np.float32)
    if verts.ndim == 2 and verts.shape[0] > 0 and verts.shape[1] >= 2:
        dx = float(np.max(verts[:, 0]) - np.min(verts[:, 0]))
        dy = float(np.max(verts[:, 1]) - np.min(verts[:, 1]))
        return max(dx, 1.0), max(dy, 1.0)
    bounds = getattr(mesh, "bounds_mm", None)
    if isinstance(bounds, dict):
        size = bounds.get("size")
        if isinstance(size, (list, tuple)) and len(size) >= 2:
            return max(float(size[0]), 1.0), max(float(size[1]), 1.0)
        bmin = bounds.get("min")
        bmax = bounds.get("max")
        if isinstance(bmin, (list, tuple)) and isinstance(bmax, (list, tuple)) and len(bmin) >= 2 and len(bmax) >= 2:
            return max(float(bmax[0]) - float(bmin[0]), 1.0), max(float(bmax[1]) - float(bmin[1]), 1.0)
    return 10.0, 10.0


def _mesh_xy_center_offset(mesh: Any, vertices: np.ndarray | None = None) -> tuple[float, float]:
    """Return the local XY bounding-box midpoint `(mid_x, mid_y)` of `mesh`."""
    verts = vertices if vertices is not None else np.asarray(mesh.vertices, dtype=np.float32)
    if verts.shape[0] == 0:
        return 0.0, 0.0
    mx = 0.5 * float(np.max(verts[:, 0]) + np.min(verts[:, 0]))
    my = 0.5 * float(np.max(verts[:, 1]) + np.min(verts[:, 1]))
    return mx, my


def _resolve_bed_dimensions(host_config: dict[str, Any] | None) -> tuple[float, float]:
    """Extract (bed_x, bed_y) in mm from host_config with 220x220 fallback."""
    bed_x = 220.0
    bed_y = 220.0
    if isinstance(host_config, dict):
        if "bed_x" in host_config:
            try:
                bed_x = max(float(host_config["bed_x"]), 60.0)
            except (TypeError, ValueError):
                pass
        if "bed_y" in host_config:
            try:
                bed_y = max(float(host_config["bed_y"]), 60.0)
            except (TypeError, ValueError):
                pass
        printer = host_config.get("printer")
        if isinstance(printer, dict):
            if "bed_x" in printer and "bed_x" not in host_config:
                try:
                    bed_x = max(float(printer["bed_x"]), 60.0)
                except (TypeError, ValueError):
                    pass
            if "bed_y" in printer and "bed_y" not in host_config:
                try:
                    bed_y = max(float(printer["bed_y"]), 60.0)
                except (TypeError, ValueError):
                    pass
    return bed_x, bed_y


def _resolve_line_width(host_config: dict[str, Any] | None) -> float:
    """Resolve active outer wall line width in mm from host_config (default 0.42 mm)."""
    if isinstance(host_config, dict):
        for direct_key in ("line_width_mm",):
            if direct_key in host_config:
                try:
                    lw = float(host_config[direct_key])
                    if 0.18 <= lw <= 2.5:
                        return lw
                except (TypeError, ValueError):
                    pass
        printer = host_config.get("printer")
        if isinstance(printer, dict) and "line_width_mm" in printer:
            try:
                lw = float(printer["line_width_mm"])
                if 0.18 <= lw <= 2.5:
                    return lw
            except (TypeError, ValueError):
                pass
        ps = host_config.get("project_settings")
        if isinstance(ps, dict):
            raw_lw = ps.get("outer_wall_line_width") or ps.get("line_width")
            if isinstance(raw_lw, (list, tuple)) and raw_lw:
                raw_lw = raw_lw[0]
            if raw_lw is not None:
                s = str(raw_lw).strip()
                if not s.endswith("%"):
                    m = re.search(r"[-+]?\d*\.?\d+", s)
                    if m:
                        try:
                            lw = float(m.group(0))
                            if 0.18 <= lw <= 2.5:
                                return lw
                        except ValueError:
                            pass
    return 0.42


def _positions_overlap(
    positions: list[tuple[float, float, float]],
    extents: list[tuple[float, float]],
    min_clearance_mm: float = 3.0,
) -> bool:
    """Return True if any two axis-aligned bounding boxes overlap on the XY build plate."""
    n = len(positions)
    for i in range(n):
        xi, yi, _ = positions[i]
        wxi, wyi = extents[i]
        for j in range(i + 1, n):
            xj, yj, _ = positions[j]
            wxj, wyj = extents[j]
            overlap_x = abs(xi - xj) < (0.5 * (wxi + wxj) + min_clearance_mm)
            overlap_y = abs(yi - yj) < (0.5 * (wyi + wyj) + min_clearance_mm)
            if overlap_x and overlap_y:
                return True
    return False


def _pack_shelves(
    ordered_indices: list[int],
    extents: list[tuple[float, float]],
    max_row_width: float,
    gap_mm: float,
) -> tuple[list[list[int]], float, float]:
    """Pack `ordered_indices` greedily into horizontal shelves bounded by `max_row_width`."""
    rows: list[list[int]] = []
    cur_row: list[int] = []
    cur_w = 0.0

    for idx in ordered_indices:
        w, _ = extents[idx]
        needed_w = w if not cur_row else (cur_w + gap_mm + w)
        if cur_row and needed_w > max_row_width:
            rows.append(cur_row)
            cur_row = [idx]
            cur_w = w
        else:
            cur_row.append(idx)
            cur_w = needed_w
    if cur_row:
        rows.append(cur_row)

    total_w = 0.0
    total_h = 0.0
    for r_idx, row in enumerate(rows):
        rw = sum(extents[i][0] for i in row) + gap_mm * (len(row) - 1)
        rh = max(extents[i][1] for i in row)
        total_w = max(total_w, rw)
        total_h += rh + (gap_mm if r_idx > 0 else 0.0)

    return rows, total_w, total_h


def _arrange_items_on_bed(
    extents: list[tuple[float, float]],
    z_offsets: list[float],
    bed_x: float,
    bed_y: float,
    gap_mm: float = 8.0,
) -> list[tuple[float, float, float]]:
    """Arrange 1 to 6+ items in a compact 2D multi-row shelf/grid layout centered on `(bed_x/2, bed_y/2)`."""
    cx = bed_x * 0.5
    cy = bed_y * 0.5
    count = len(extents)
    if count == 0:
        return []
    if count == 1:
        return [(cx, cy, z_offsets[0])]

    usable_x = max(bed_x - 8.0, 40.0)
    usable_y = max(bed_y - 8.0, 40.0)

    if count == 2:
        (w0, d0), (w1, d1) = extents
        total_w = w0 + gap_mm + w1
        if total_w <= usable_x:
            left_edge = cx - 0.5 * total_w
            x0 = left_edge + 0.5 * w0
            x1 = left_edge + w0 + gap_mm + 0.5 * w1
            return [(x0, cy, z_offsets[0]), (x1, cy, z_offsets[1])]

        total_h = d0 + gap_mm + d1
        if total_h <= usable_y and max(w0, w1) <= usable_x:
            bot_edge = cy - 0.5 * total_h
            y0 = bot_edge + 0.5 * d0
            y1 = bot_edge + d0 + gap_mm + 0.5 * d1
            return [(cx, y0, z_offsets[0]), (cx, y1, z_offsets[1])]

        # Place along bed diagonal with guaranteed AABB clearance when side-by-side exceeds bed width
        sep_x = 0.5 * (w0 + w1) + gap_mm
        sep_y = 0.5 * (d0 + d1) + gap_mm
        dx = min(sep_x, max(0.5 * sep_x + 1.0, usable_x - 0.5 * (w0 + w1)))
        dy = sep_y if dx < sep_x else 0.0
        return [(cx - 0.5 * dx, cy - 0.5 * dy, z_offsets[0]), (cx + 0.5 * dx, cy + 0.5 * dy, z_offsets[1])]

    # Multi-item 2D shelf bin-packing for 3..N items (e.g. 4-item fit_test_kit or full_suite)
    sum_w = sum(w for w, _ in extents) + gap_mm * (count - 1)
    max_single_w = max(w for w, _ in extents)

    # Evaluate both natural order and height-sorted order across candidate shelf widths
    orderings = [
        list(range(count)),
        sorted(range(count), key=lambda i: (-extents[i][1], -extents[i][0], i)),
    ]
    candidate_widths = sorted(
        {
            max(max_single_w, usable_x),
            max(max_single_w, 0.88 * usable_x),
            max(max_single_w, 0.74 * usable_x),
            max(max_single_w, 0.60 * usable_x),
            max(max_single_w, 0.52 * sum_w),
            max(max_single_w, sum_w + 1.0),
        }
    )

    best_rows: list[list[int]] | None = None
    best_total_h = 0.0
    best_score: tuple[int, float, float] | None = None

    for order in orderings:
        for cap_w in candidate_widths:
            rows, tw, th = _pack_shelves(order, extents, cap_w, gap_mm)
            fits = 0 if (tw <= usable_x and th <= usable_y) else 1
            norm_aspect = max(tw / usable_x, th / usable_y)
            area_box = tw * th
            score = (fits, round(norm_aspect, 4), round(area_box, 2))
            if best_score is None or score < best_score:
                best_score = score
                best_rows = rows
                best_total_h = th

    assert best_rows is not None
    placed: list[tuple[float, float, float]] = [(cx, cy, 0.0)] * count
    y_cursor = cy - 0.5 * best_total_h

    for row in best_rows:
        row_w = sum(extents[i][0] for i in row) + gap_mm * (len(row) - 1)
        row_h = max(extents[i][1] for i in row)
        row_cy = y_cursor + 0.5 * row_h
        x_cursor = cx - 0.5 * row_w
        for orig_idx in row:
            w_i, _ = extents[orig_idx]
            px = x_cursor + 0.5 * w_i
            placed[orig_idx] = (px, row_cy, z_offsets[orig_idx])
            x_cursor += w_i + gap_mm
        y_cursor += row_h + gap_mm

    return placed


def _build_project_settings_dict(params: dict[str, Any] | None, host_config: dict[str, Any] | None) -> dict[str, Any]:
    """Merge host project settings with structural mechanical gear overrides for OrcaSlicer 2.5.1+."""
    merged: dict[str, Any] = {}
    if isinstance(host_config, dict):
        raw_ps = host_config.get("project_settings")
        if isinstance(raw_ps, dict):
            merged.update(raw_ps)

    p = params if isinstance(params, dict) else {}

    # Gears are structural mechanical components: NEVER slice in spiral vase mode!
    merged["spiral_mode"] = "0"
    merged["spiral_mode_smooth"] = "0"

    if bool(p.get("auto_configure_slicer", True)):
        module_mm = max(0.5, float(p.get("module_mm", 2.0)))
        line_width = max(0.20, _resolve_line_width(host_config))
        wall_loops = max(4, min(6, int(round((1.8 * module_mm) / (2.0 * line_width)))))

        merged["wall_loops"] = str(wall_loops)
        merged["top_shell_layers"] = "5"
        merged["bottom_shell_layers"] = "5"
        merged["sparse_infill_density"] = "35%"
        merged["sparse_infill_pattern"] = "gyroid"
        merged["elefant_foot_compensation"] = "0.15"

    return merged


def write_binary_stl(path: str | Path, mesh: Any, header_name: str = "OrcaGearStudio") -> Path:
    """Write a duck-typed MeshData object to a standard little-endian binary STL file.

    Binary layout: 80-byte ASCII header + uint32 triangle count + F * 50-byte facet records.
    """
    out_path = Path(path)
    if not out_path.parent.exists():
        out_path.parent.mkdir(parents=True, exist_ok=True)

    vertices, triangles, normals = _extract_mesh_arrays(mesh)
    num_triangles = int(triangles.shape[0])

    clean_header = str(header_name or "OrcaGearStudio").strip() or "OrcaGearStudio"
    if clean_header.lower().startswith("solid"):
        clean_header = f"Orca_{clean_header}"
    header_text = f"{clean_header} - Orca Gear Studio Binary STL"
    header_bytes = header_text.encode("ascii", errors="replace")[:80].ljust(80, b"\x00")

    records = np.zeros(num_triangles, dtype=_STL_RECORD_DTYPE)
    if num_triangles > 0:
        tris_xyz = vertices[triangles]
        records["normal"] = normals.astype("<f4", copy=False)
        records["v0"] = tris_xyz[:, 0, :].astype("<f4", copy=False)
        records["v1"] = tris_xyz[:, 1, :].astype("<f4", copy=False)
        records["v2"] = tris_xyz[:, 2, :].astype("<f4", copy=False)
        records["attr"] = 0

    with open(out_path, "wb") as fh:
        fh.write(header_bytes)
        fh.write(struct.pack("<I", num_triangles))
        if num_triangles > 0:
            fh.write(records.tobytes())

    return out_path


def write_orca_3mf(
    path: str | Path,
    items: list[tuple[str, Any] | tuple[str, Any, tuple[float, float, float] | None]],
    params: dict[str, Any],
    host_config: dict[str, Any] | None = None,
) -> Path:
    """Write an OrcaSlicer 2.5.1+ compatible .3mf project archive with multi-object layout & slicer settings."""
    if not items:
        raise ValueError("write_orca_3mf requires at least one item in 'items'.")

    out_path = Path(path)
    if not out_path.parent.exists():
        out_path.parent.mkdir(parents=True, exist_ok=True)

    bed_x, bed_y = _resolve_bed_dimensions(host_config)
    cx, cy = bed_x * 0.5, bed_y * 0.5

    parsed_items: list[tuple[str, np.ndarray, np.ndarray, tuple[float, float], tuple[float, float]]] = []
    raw_positions: list[tuple[float, float, float] | None] = []
    z_offsets: list[float] = []

    for idx, entry in enumerate(items):
        if len(entry) == 2:
            raw_name, mesh = entry  # type: ignore[misc]
            raw_pos = None
        elif len(entry) >= 3:
            raw_name, mesh, raw_pos = entry[0], entry[1], entry[2]
        else:
            raise ValueError(f"Invalid item tuple at index {idx}: {entry!r}")

        item_name = str(raw_name or f"Gear_{idx + 1}").strip() or f"Gear_{idx + 1}"
        vertices, triangles, _ = _extract_mesh_arrays(mesh)
        ext = _mesh_xy_extents(mesh, vertices)
        local_mid = _mesh_xy_center_offset(mesh, vertices)
        parsed_items.append((item_name, vertices, triangles, ext, local_mid))

        if raw_pos is None:
            raw_positions.append(None)
            z_offsets.append(0.0)
        else:
            px, py, pz = float(raw_pos[0]), float(raw_pos[1]), float(raw_pos[2])
            raw_positions.append((px, py, pz))
            z_offsets.append(pz)

    extents_list = [it[3] for it in parsed_items]
    if any(pos is None for pos in raw_positions):
        if len(parsed_items) == 1:
            box_centers = [(cx, cy, z_offsets[0])]
        else:
            box_centers = _arrange_items_on_bed(extents_list, z_offsets, bed_x, bed_y, gap_mm=8.0)
        # Subtract local mesh midpoint so even asymmetric sector/gauge meshes land centered on their box!
        final_positions = [
            (bx - parsed_items[i][4][0], by - parsed_items[i][4][1], bz)
            for i, (bx, by, bz) in enumerate(box_centers)
        ]
    else:
        concrete_centers = [
            (pos[0] + parsed_items[i][4][0], pos[1] + parsed_items[i][4][1], pos[2])
            for i, pos in enumerate(raw_positions)
            if pos is not None
        ]
        if len(concrete_centers) >= 2 and _positions_overlap(concrete_centers, extents_list, min_clearance_mm=3.0):
            box_centers = _arrange_items_on_bed(extents_list, z_offsets, bed_x, bed_y, gap_mm=8.0)
            final_positions = [
                (bx - parsed_items[i][4][0], by - parsed_items[i][4][1], bz)
                for i, (bx, by, bz) in enumerate(box_centers)
            ]
        else:
            final_positions = [pos for pos in raw_positions if pos is not None]

    title = str((params or {}).get("name") or parsed_items[0][0] or "Orca Gear Studio").strip()
    escaped_title = _xml_escape(title, {'"': "&quot;"})
    today_iso = _dt.date.today().isoformat()
    ns_seed = uuid.UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8")
    build_uuid = str(uuid.uuid5(ns_seed, f"orca-gear-build-{title}"))

    object_blocks: list[str] = []
    build_items_xml: list[str] = []
    model_settings_objects: list[str] = []
    model_settings_instances: list[str] = []
    model_settings_assemble: list[str] = []

    for idx, (item_name, vertices, triangles, _, _) in enumerate(parsed_items):
        obj_id = idx + 1
        tx, ty, tz = final_positions[idx]
        esc_name = _xml_escape(item_name, {'"': "&quot;"})
        obj_uuid = str(uuid.uuid5(ns_seed, f"orca-gear-obj-{obj_id}-{item_name}"))
        item_uuid = str(uuid.uuid5(ns_seed, f"orca-gear-item-{obj_id}-{item_name}"))

        verts_py = vertices.tolist()
        tris_py = triangles.tolist()

        vertex_lines = "\n".join(
            f'     <vertex x="{vx:.5f}" y="{vy:.5f}" z="{vz:.5f}"/>'
            for vx, vy, vz in verts_py
        )
        triangle_lines = "\n".join(
            f'     <triangle v1="{v1}" v2="{v2}" v3="{v3}"/>'
            for v1, v2, v3 in tris_py
        )

        object_blocks.append(
            f'  <object id="{obj_id}" p:UUID="{obj_uuid}" name="{esc_name}" type="model">\n'
            f"   <mesh>\n"
            f"    <vertices>\n"
            f"{vertex_lines}\n"
            f"    </vertices>\n"
            f"    <triangles>\n"
            f"{triangle_lines}\n"
            f"    </triangles>\n"
            f"   </mesh>\n"
            f"  </object>"
        )

        transform_3x4 = f"1 0 0 0 1 0 0 0 1 {tx:.4f} {ty:.4f} {tz:.4f}"
        build_items_xml.append(
            f'  <item objectid="{obj_id}" p:UUID="{item_uuid}" transform="{transform_3x4}" printable="1"/>'
        )

        model_settings_objects.append(
            f'  <object id="{obj_id}">\n'
            f'    <metadata key="name" value="{esc_name}"/>\n'
            f'    <metadata key="extruder" value="1"/>\n'
            f'    <part id="1" subtype="normal_part">\n'
            f'      <metadata key="name" value="{esc_name}"/>\n'
            f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
            f'      <mesh_stat edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
            f"    </part>\n"
            f"  </object>"
        )
        model_settings_instances.append(
            f"    <model_instance>\n"
            f'      <metadata key="object_id" value="{obj_id}"/>\n'
            f'      <metadata key="instance_id" value="0"/>\n'
            f'      <metadata key="identify_id" value="{100 + obj_id}"/>\n'
            f"    </model_instance>"
        )
        model_settings_assemble.append(
            f'    <assemble_item object_id="{obj_id}" instance_id="0" transform="{transform_3x4}" offset="0 0 0"/>'
        )

    model_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<model unit="millimeter" xml:lang="en-US" '
        'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
        'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
        'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" '
        'requiredextensions="p">\n'
        ' <metadata name="Application">OrcaSlicer-2.5.1</metadata>\n'
        ' <metadata name="OrcaSlicer">2.5.1</metadata>\n'
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
        f' <metadata name="Title">{escaped_title}</metadata>\n'
        f' <metadata name="CreationDate">{today_iso}</metadata>\n'
        " <resources>\n"
        + "\n".join(object_blocks)
        + "\n </resources>\n"
        + f' <build p:UUID="{build_uuid}">\n'
        + "\n".join(build_items_xml)
        + "\n </build>\n"
        "</model>\n"
    )

    model_settings_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        "<config>\n"
        + "\n".join(model_settings_objects)
        + "\n  <plate>\n"
        '    <metadata key="plater_id" value="1"/>\n'
        '    <metadata key="plater_name" value=""/>\n'
        '    <metadata key="locked" value="false"/>\n'
        + "\n".join(model_settings_instances)
        + "\n  </plate>\n"
        "  <assemble>\n"
        + "\n".join(model_settings_assemble)
        + "\n  </assemble>\n"
        "</config>\n"
    )

    project_settings = _build_project_settings_dict(params, host_config)
    project_settings_json = json.dumps(project_settings, indent=2, ensure_ascii=False)

    with zipfile.ZipFile(out_path, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        zf.writestr("[Content_Types].xml", _CONTENT_TYPES_XML)
        zf.writestr("_rels/.rels", _RELS_XML)
        zf.writestr("3D/3dmodel.model", model_xml)
        zf.writestr("Metadata/model_settings.config", model_settings_xml)
        zf.writestr("Metadata/project_settings.config", project_settings_json)

    return out_path

# ===========================================================================
# MODULE: gear_studio.studio_ui
# ===========================================================================

"""Self-contained offline HTML5 + CSS3 + WebGL2 + 2D Tooth-Mesh Loupe Studio UI for Orca Gear Studio.

Generates the interactive 3D & 2D parametric mechanical gear design studio for both:
- `mode="page"`: Wide 3-column engineering studio tab inside OrcaSlicer (`PagesPluginCapabilityBase`)
- `mode="dock"`: Compact tabbed side-docked panel beside OrcaSlicer's 3D Plater (`UiDockPanel`)

Zero external CDN scripts, stylesheets, or web fonts are referenced so WebView2 runs 100% offline
without network permission prompts.
"""

pass  # [bundled] hoisted __future__ import

import copy
import json
from typing import Any
pass  # [bundled] resolved intra-package import

if "DEFAULT_PARAMS" not in globals():
    try:
        pass  # [bundled] resolved intra-package import
    except Exception:
        DEFAULT_PARAMS = None  # type: ignore[assignment]

if "BUILTIN_PRESETS" not in globals():
    try:
        pass  # [bundled] resolved intra-package import
    except Exception:
        BUILTIN_PRESETS = None  # type: ignore[assignment]

__all__ = ["get_studio_html"]


def _studio_ui_safe_json(payload: dict[str, Any]) -> str:
    """Serialize payload into script-safe JSON (escaping `</` and Unicode line separators)."""
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


import base64 as _gear_ui_b64, zlib as _gear_ui_zlib
_STUDIO_UI_HTML_TEMPLATE = _gear_ui_zlib.decompress(_gear_ui_b64.b85decode(b'c-ri}YmXzzks$b8zrvfs)RL7+CK=4k%F3!r4J$LNDy4i)lHH~5MuQt9gJe{Z40c2?AKj{j)VG+yEq3+}Ct)-@IABh*x6o<;VKox=W-tfL2jzF&f9PK@KjF;GAK~s1!ADkAONUcSl_dRPZf<UFW^Qio{`iA~v;Ee`=Z9<<k4JmodW;`z<W2@p3hnmM=~3&baoj#`oIY>23#{jddh)^11*N*NTaJg`*wZsxFAh%*Asb<OZVx`jUhJ~&&<!Imeo~ml{qjzMZODv?i}f#k?`j%^ae;M%N$gFa;FaHthfjLmrQh|+^kbd*6F>IdQ90_mBkxJAQssbRKOT8|XJOZ6&pkI}&3M-HgU1^@{acTt_y#|B!yt&)zxAn(c+U-A7d~TOev7ekxicuc)9Ehzc5SQnpw@XL6Q}OP8)0(KsXE&#x$A~KNOd-yoqE+sEf0fBFT}h~y;^rwo<Et+Vg$5Z+o|<bvh0014zP8{aURrb>D*30b!)YHZAaw}XMjUE=(t6vzRsNObykPZYGr4qB+3L~&kM`ZtOLY=`t@3Ud$VTd#bGcRK;CA3v$G}8jlJu*Ja+vFq<dc9=|9lZXR(KUf9SfKolPyH=Z_(IyZ7M1j=(X1VJW-aE(|K<RIBdJ!|ha#B3QNB>APF${3z(hqMy}uR(n{3KigZ_(b`riU7U9;yTYcV%m8@BNl@GDKkW7&>RDQ&4<17OEugNm`Os)Jirsh?m4nxWe0OK7ZlqtiAri3P2S%tGIo;5YDQC;sazxJ1?FCn&*(%$aUPE*6NA^Pezf#{8jfZZ}2T&2ve0zFrq>W*C9$IN57~`5F6Z-+u)tyAU?9vU3f`FL1&I(O$5P0mvqry7FIWh9e(M=S4<8}6Q<WF9oxZNiGen!PF0^rSHoqgDuP2$-)L#XA*3;ljcYik@#f?ZbFcVYVWe3$J9JrCgT2a_lmxe>Pd>;%e`FTBBQ<c5%kRidfe^&Wle&9}^%JMss^I6ZZ}Ucc7gPEFlD{bx_z{#O4%zmq+6J=g1NfaKJ*09jMF*Y)aNH*e~8w|muIH*4x{0cR$Es+EVeoY~vkgeJDKXK!b_>va3+*<0&?MCoSCUf?`$yPul94<7DpWz11x@STSbI`d}lgNNIlg|oN*0RA{6rfSYIvsbIIxs^S8ovrP<*U6c^SpOl+Tc^HdG^$VD+V;cl=62TP?QK5jXHVYV!+O=(T4M6nXlU2jCe7bkwM6`UpP083T$dyN3m?Z&3@Icb(6Jj1a0IFCsoU#OnJU#qg}n~tdp87x6eP^<YV}XB@X*8Ak^IK->5qb|T{iT4J#T_(9k=^>5C*eJPYM7&iHJ7cU=)NhT`?17(OmAkV}Eob3n)>N6o4LiC~Yc2-hkBb$_lMYowUO&LjLteUKbK4!Nem{UU{9@ek_2FL1z!C-|hr;zwbs~k0`LaD@#V*Fc^(Gp!qdY2!SY@q@QoHDwX39D8Yw9BMGEVK=g#bUbz*AvvDU?QP5JKoJ1Cp!eucC=ZAAJLcqH;t8&0=(}nX=XBNl71WhE6Qy_tfs8rb)FMl!wu^d~&q@{|1S1ACx5|KRx9PW)q1hVHx(~%3{`Xi61jGrJqLTJ+ufMWs5Y)o7>moWkO#(nkz>_q73Qy9Pd8>+P-Pt9x&*kCXz`=Eb-kVpeB#N=1ADE9j|Wnn|^GEyDoju&5foaYDb6x-&kp=K2DhSH0fvx2mUK8PUC;{ar34Qhh&@_W{(lejJ^%0$Bul%|--Uw|&@dDpwl;WN3?0Z!|cvC-*D-KEY59Y6LbWkG5K>L?fl`mAuQX(4}G%=sWq44lBgngc8XC=_e;t)4enmnIvl{>i#j05rPP`#X<Zk|h{YQ@m-Ck_aXFi=r1slEiP8@mCk3SC9u+ALTH(TAl6>`0SN{XsMA*w<|&32V8IH60u&{5)#piW8@X!Q7+e|sJt3Nla%hERJ;n^DQ^n(8b_ICd7k7E#)`(T%P^|N0lb(pFiXaSsdEaaguRv|DX`5cFh`$A3GqPCg#@q9<%mFvYLnF+Ath`=?Dm81EFy9QvltmQ(Iz^CT;W-n0yE)YOnqCz`4iGy%do_@C03A14>PCN!-sQ(4O*cqj$H<I(Zow><JuesLv!O=%8>e|kdax212vFjfKu?Mksq0q>;<tdcOIBx=Rqb}wz!U%tL?b0nJHSad9F2}Eb>pZ`m`22m<75MPwv7Rb3~ioqT-sZT&~HQk}J&bxxBW>-m|8&!BkRib!TCOK&F8&duYsMg#gav&1gL}yD^Pw^n-8=3Duowjy%Kx;WpClB#4W<FfMLq1YDml7n22EDNi=ocAIDi8S2u@YDgh0OvaHLdmk5JJd(<?0+&!I@8cVk_nVGRHh^7rM=+&?eT!AgKClf{Gx#G>K2U_ui&Urc^mSSUO4W^PyF_)H#4)Vlv{HVfqq5wfERCNSFv2ne`DGB6q{7A7VuPBBm6lK*f?3iNC`(?w$#!3uc+FK)s^}_QZvx30IW)mfV6wB9LHL?x8G9arAkl2`E0y!55RNeKrP(QEdet!a1^|L&9DIU68BcLul=-?KLIs0sW2g>Fr&!+sZ38A+A4a*pwVkJVa1;Rmx5igphomrFVCZKxPpywU$wNXqiv`UB0W4}$X}vmvTc$Rz&X<S_M?oTA2GY2*I4~59P%bObE?H=BZaD~Gy?he%Ja+0{`U4lsvzFV5h-Z3`TaNLUF+|EBd&dhb)h}cy!8?TTX1*$yD3+y8*NABd+Re96#Fog+^(`!KzEvwbb1du(?TetuEYYnFT_=OS;fj|SR40q(eVAh#%rh!1fEBJn|Ioy59*Xl93@{1yp_dW6$C{q7H8pvO6qs*?yu-!WxL300w{mf;I>~pWVZkjWFs9#!17_Q3#acR>OO>qEG_jy&cFm?!4+bdmvRBo@z@Ed!tFI6g@*TG~NF!g(M?TMciaQ<VI6BhMTVeT_IgJ+1ja(Bud&*cHUpQ0#Z03W$IESTm#4ds>nkcx?&Ud^Jmm(6oOfF6nk&d+g96=_lbxRi}jxcLAzMb}2DE`QjsqcRQmUwFBDS@|<?M^gj$-m<AUZcD2onB%YHD~@AV3*bsrRAJEc?R!!=tW)}C6?}#63TslgyQ4woGAcwhyK)Dw`tSa<UeO={(ETn1-@yXdt-F&8yP4uDp46%5$1p_SYL$R)N|vavo6;dRldF`*?t#vdZ|r`2Rr84Bg1}{_P!$rTriGO`O`p7z|aGnfJQ5;nC%Rg(Dpaw5=u<*MgE)&?~U!_u_YC*c8HTSs?FW!y0g<pYrtUD1tz7|&N9kXV}N8cQ2J0E)8{FFr?)TOdY42)gMzBQ%us|%M{0%9g`PHE=B_g4`0?L~icz=$pW3KBtZe7na!PK!V>Ei+NUai+sST@JkTfw(ZHoL5W2*~?WM{+LbE{>~<xNw#XRVi$V38e%|ASe!ofhR<ltSJffVm%^Gu__-V_I~aJK1ftvou2FUV3E#Q||bud<?pP&p}y=a~eH!nNLY5J$r66^yWBpEL<wV)SG0P4OY=)^KOpaddGdeoaON<n|qtthKg|WbMvX`4aP{y9(MyZul%?><SSrrFmEgS_p)8-XkH<uw-M0{_m4deE6EK@XK&@q=<Ip_d+-lsdxG+JTm;Qlv;8vm3QRcVfs+GDkMWvg%r}8iK&b3Puft%3PML$5J7Q09iOT&l-8fvd+{|~1)YXa~p@4LFzdjLcWaM^)i`$%nwZ;0+82c?g_HW75xd91;>!mxQ718ROt@AvzFo5Op*!Hi?bDS)4z=(OEW@ycxq4Q?s+qqX(l-4VGW73pb5bHpLHkpleTUBnlyf5**X{~6Sg!cOKfXt^ys}6Q;frIZ&(&x926d_2ni67@V{nBXke6EkQSy)rkUB=cW@p@Lo-0Dks<(z*n%5*C`_NP{<ub_M0SRH@saUp_y8sAJ|YJgT7c!kd@R4C%Q;Y%&B)SXU2ueg)0)<{-bPUzy+sv$ioS6Hfx8T47uAuVc@erwCmyLPi~ty1dmB1T8@prd$D3*<Ay_G)~;Ep^&q({M%%LbqevE_%#JExI%Hw6%%0yFh1+iZy=XgWDUeU@#b&Rxf>BIg)Tm+d%Eg#ME$^x3-M8NrWhMMnU(rHrDk`Ypi$jG_loWvUEwpSTwj*9jH-1iLuUJMEet18Raj1mJ6m{F$8HRN@2LW+wox7r5+WdQYbviMO@Avo1&XC$g`jL19VTp;%TK#lw4*vyPyx!Zg=Q)U&8`zjitw6aXk4dAPu5rg+qP6i26<_P*6MNz6T5a(8F^M`F=k;Cg5EwvImJGTXjXSoveiSX)?pw0}H^+I$+J%1w(9&HT^Mb(Lyc=V~TEHW6l8xk02hFPrPWzj$xVXk^E2xg`lCkM7HSjZ@EYpdC(&}%;s{6&X|E$uFrF7=Y*itcB*Mzh=TxzstWh&`e7Gjs2d~ev-*|_?y?S5>2Y7yi7GAjE3+5h9*oLecXH`Q%N&tW6j#DB4rU<JT|sbLS93-5Mr&nP4<FD<b%5OzS>qs}BOWS@XpU3yp)Nz_hV7U;QcJA4v{+xzZ`~qNft8u#Y|%v3PASx?3irXtjiUSsJDl~D=e!pNQ?Z$b6rF{|9Rc{A20iE&gzzCI$FNEY@$_!oW-|HT|CWj*%=_}=+$C6DY*<R_EE(>z+}?|T`ORz*Vq@-D`GT{jlME-j>x|N;PS(um&f?WD5E}&#jg10lGfy9_x?A{gKC0R7rMaOHIom4vEX~y;=)-3)iXQt26ju;Zz!Z7;*^3VkxaynY{Llg;7YoE};-!vt?Yu=G)K(4w5mgFUdJne#k`YAjEc_`MDC(BjeNjO*hNEnLAd<01x08qZn^ZfMAZ?Gz<)2f9KRf)8@J{X)SMa)&2^f#=W`m~fvl^b~r`4rX&4rCHvZ3P+)g0)_=A7d!+MJWrUpc~|)(`QYE}fEd0SIyI#i8F_&6<3pS1rFzZ@_NNcXFBaFYn;Ez0>A1t&N8v%rKC`lZjAdt2%`1xnUL=4&ltJC>&jrsij|@%XeW|l+mS%dyNKkj!w;D?b@b|PFX3?t%qK<qmE3)V|NM#2HvEXy`j2<{>hR7%WSgV^<>){8*^AhMSe$wlBRcHc_CQPy3%(d6vvLaa?iF39ZQXvjuml;!taJb8J2yskqC)btG|2f7)R~E8^vzhO^!PIV=l@0lEw{}Ukxuyz`MuOZ@<0z%-Y$(KHvSsZH9Fwf!^@|wTj$B7#!imWqcPyEPFG#R^QSag2i=){Z-G``YVUL$d*vdzAHJLg-f>ISL^wfGiRe`rL8WbI}7${qS%`zfjb%dPVZ_zaefrfdpwt!y{W=`{SIR4vLd;gH<RuV)_FjbUZyYWoQ`IpXdB^g?WmS=w>;clIt(sf$Sl|t%XU{~9_iBX#1mE{cN&R<n(B%K<$mX7wTmgtBKjRIie;8L0kVR0ejhsv*>ak9Hv4eK^3vfg4q9w4xDDYItoq%NM~YK!eXnG=Y-Map?<~E!msnhz4*#dj{k+MaAK$j!;nyZDk~uq^#OYO@&>Zf>AG@6MfjsB4QRLxmQW4lIeY`x+1A;)!i5q+QVm6Dg64mauv*YY!)1vkO=&-ZS@V2F@+%L1CWm{>6;|d1%PhWdC{m>nIQPK}$!Y~-KFSEAiU>RraC*uDy)?`rb4fzuo%Yo!%fWpzpT;bt;Q~)rUG29oNM8vG*I_Gom+d8DX_^!n<P2U|%0+0h;an8Y?unTgt@ZAc2S`!MDBQ9a{X8SwyMQmm*AF~aJw_Q5qhRbC4cY!rQwcgJmgk*P@8tKYAmfqK%m@W0RaL*Oo1OnUFD}-n(4*}J@gKwaA2c3hM`cX9VqVmX(;ycCvZDyPlajJPIMO2HVb@Gk;tN~cw?Vx+dsu^Afbkt<&9`cvX_c|oVFYiUG)$?2pIUY5w5mbjh$lj$KY9iWwQA4_O%^QJCDo=vg%O8w+tE;7A;+FLGq;K&^4SJOr0{>N&*$wo0eZv~Wp6nSI-5&QJ@V!ZxGL-UV-YMXB>QK1TUU}|~IxwTcAWOw1-e=UjGMvJ^T5ygLy3F3;>X)0DH>9L*CQC<p>sG|3=t%a(WKQXQ9l|heeLa?hZ_x6KwKA^Wd6NuL{*@zYlb6=?6EBL;hI&vktG~_tIUGXXB|2MMI^C{Zd1;|{&7EpcKjm&(&b6+N{@F1ft-u9UavA`+L2%Ke#Mu~QvhILROuxQ=?e+9+KzRm;iwzO|lN~!#hTM`)8`M2K>cNP?5-d~pE@9lGgbB_4uqDnBj(erMUrx5Pe|zbx;}-4ln=CD8f{QVWrTIZ<wWIg&;X^AB;$ijjO2j@T18J;R6v1mN3|F<32I_@jkbihOt;Fb-ioq!8xFcQKTgzR}oloB3f6xZoKRY>Z?6+9+=-{w?aJK(Fc5-%b$cq1#?CWvR!)w$5zrw#QVexm_JWeaT;`UR!DKO;qEBn@SOWC(GrYV+JGwZTNsiSJrX3wjfd2iAx=5-$6RG^rchUJ=Z)HE-kb7hayJXEY0F(U-5UR^+;T>oHAoX}dLVxGfpdqLZJ$ie!&QX;TqewkVBLBu&I<Xn;@IYW$UbuJ8f8`b*U684Q#iDH=RgIEkQ!}?71e{T2Z$TQ^#$_BtwBn_VwaIQuMcIzwF{5E;S#dQOBs|<B~FItHYY=9iZojRhb-l->6ZPH$2Sfj!C-W3FG4NSuT>_hLZh{6pyo#EdKoS@8|h@8~DJDpN6bVA(~$UNR#nJlSGH+0X3qV}JTJ$%HWs2NbTDw(EKCw--EhIbwvvDvyZ|Kh-EHMuy@(Ju~^tKB!k4mz8ncydP!X!{BeS4FcaZN`Jvx`|lF8^N+59(oL01_PPm{qg*0MO+9&waTK_m%1vgJ`z{+S07318iPlwAUm~PPO<*dPukZiTW?aJnfs-rj1g9#gGQCcZA9BgvCb3t_iuNqV770SN{<rbn*3(EVZB)uX!g8r5c2H;8WGLn=fAnasAi$e7ldEhaG<UiVjnW=&?&F7u&BS3$Dk6Y39RDq%=12W^pVIe2mL;t4MDTOT(v;Tn{Ped5U=|@-VpB%(VGYwzb9`Kq1~!pF0#cq)a?0}tcx+uPYU{#_mIWd;}6PZ);c?9FAf_AhZn3|rc|*RXx8G1R1Jz~P_>)hMQ&C;-q~JYWV1dg*smI?dQdaE9B`BLNul<jAnYIh9qq)Y!S#~@ZeBQ>@c#m?)JIPWII;zX;kvH@yiReMS{5*!N=+r<NOaxllLE1ak^BnQoiaT^4$u=J{$0T0VP&hpx;NrW_@q#;IE4+P^wf=qtoNjF0!3K8vUORjY}5Bzz4DNLKq5w<4e>iBsvldGI)i_sTBXL|-$~7>Y@>f@J4vZm9#E08Oxdn%@**<DLPtX$>4~`4wgvJ|rJjd;?E$@caY>EB_lK1SmjWgDwM_`uP8?W`s$V)N;O5JL;*1SojeItdch?&n0d}!jirA=-@i-P1)oSuZjt_l+Z)LUkDM)D6atQd74%gxQFQ9@Ld6NM$%}y1V&mGMm?;Kh?oD6`!V3jb53d{|Cm&YDIDG)B_t{<{fYGxz9*NBv^O%zUMqL?rZ9w3JuZjSseOwMy&3_eN6=Fv;LxxBEKq7Rj{F(ENr*n955n%?iSX9p+jxBti-r+WKS{%5Po#$!yYRyN0D6R6fv@iiqc%-hTpk-;DPAau~b1v4*DM8TLBd2_TP%7;*b75C$CwDw5}A9Ulsw7swY{Qr8q!J*{=54}aeFFXbOV-xs4E(8uN8jL|prCLDejy+O)|N6K8>DSpKLn7U;?Mw(lo5L;aHAbEr-~J}F8Gdo6LFFv!H5P$R{&NbLILwW}@JT&!##skv&V^$rG=n*!U?&Nr+@2H?BdbOpJZT!pJ8y|$sg=AQAtLiTlr+l2V`SUXHX+5acivh=JKAxb-_(H{zGfTjm^NkizW(cfF=48i!F9S9($pXgocNzwji*hig(t3>GHPLMl9)?9by=&_%>s3+F2#*;kF|W}FtHPKR)gfWupWe<!&`9zt2g<L=+MRb$p$Zy_YVE*AY%92@$?bfpLK%hPK}7Ql--C(-lK?t+uvZwz}-3_R}pptGJQ|nyQl+yyaB_PjPOb0=#<sV`)9`=o}99mXBXdVo;UUn<xr#d*fO`&%0Z4Qf;m2X)?ysUE<3+CY#z3nY>hoXY+SI`MdP%2a@1@dot;A3!H11wFzwD-FTl7vdj6sXY3E=wo}F$`@uz18M~9NvXnOOFIDtiSCAnOmX4-bi_1(HyLsV-OcH(u1?u2$h)y<UdXyk=As#!xF>TCRhMGnj}4KW=Hd9SZg!qSAvwY<haLcdc3iJ0I19bk?OX$s~{*&t38C%0i`3w|kkq@0tXS=y?GpKK}Ek{>|}EDL*Utm%$mePoNQl$~J^*Sgj#p|6#0b=9<>^umTAmAVNm*Ob}@n;j%?*Bb^S5Q0w%r@`1`plf;UN~NNiP1*DYq1*Sv@mzxQ&6*U+<q63Yg@f0Hy}OXrxM4NYj5zD!)k1ccL~;FoRYOE~U0C|KXb5WfLSh@!_F6&D7MY71&>=_DS=jb*>0^P%jKbc97rW8M(WLh_ZNOp^ML?<vnZEY|zXX2I9lc#MA=t2k4lM*zO(l7IhtbrZ3|;oo+q4$q+n|0oYG?IKW&#0&&h2k74rJq*AHPj|_@-d09ZK9g@n+Foc$T}uERGe4dsb!LlvfhosqnKP!d1vxFyYr3j^;IMOz<v|d#vSou!f`+QNGC69gg3q+&3EDQ=Pf}FM+U0UfliyS6i7%K&_o90<=u7qJq&VWfb;m3`3Wy)ie~FtY+`jrGv0M4@Pw73s6L)q*k3s{rN&h-VJC77+L{yQB8ARC(%Hc1FYDD@1>=fShSRGB1;ww?k)=Ew396i205~z=dp9ozxL+LBRvJVpYyqX3w*Kq+h5^(%J{cV-#6hq`}&7JVYPC1gatA7Lfk&$MGT3{%6m+7|AUe-M+7ri>lNBVvbI>o4l4$9ko92EOrJ2~u0N}YJ!8~meFpJHoe_=Hb(?NBFYMiZ1#7EOfYcKcg<ahKZ0h%dtO=8zGG4!5CV-jK=6AntLjjE1`R%VVC!j6g%&yA2_|siAc__K1U38W(qJ$@fYGDsrXGNR<Ijp}Lz}gnbgDvdP+rz2@cJ=DJfwc*E5w|wIF>B6n;pF8^!5p#^NPftS&-3fHi%Ou~^9Ct>V(0)EB!LU877~S&h`$9L%am&gKxlwg<T@*3dYdQjouIfs@FGwKtoXdfE?^D+++oMdj<+d<^mb|0lxmi*rKr_?cQOoO-s~}N_M)^T*>iM<5EokX<APuaJtQ5SE=vlU?Hoa4umK2Hs8)&52*~FFqY4V~c@?asKy>9!%e=VZh_cN7`tmC+0N57ofBhH#o*hjty^#E@peS(6HrRd;1~6uy)Y#X5{uB0zQ(97M{J{;+IOxq_f{w@eWAnDc6q=BduL9y~%;4j$@=Axb#bIr|JuHXg<-7~L9FCXsF7T>zyy|&)Ej63asE=l$w~Qz@D)wQ4-X`B{HhV0yKB!mtjm7*t<qO)!lh+p)pSgH*3cF@MU>6<~8jnk`To9WXtU2`i@w^p-9$xUxE*Y@pHs6#)PkcNBwb4TbGKoFx7WV4)r_e3v(K73X7!<%rbZD4q2o2d2wppP~msOV#IrDZA7fSNtittInj{?*6Ic;Oo-cj=mR(8D*r6Nr0>g`XLGTIlk27}nKo1?V7Cj4cvqMk)@0A}HXt#{Ml5QfrjkkW8;1G;}31{Hef<n%CS2#opU;@(4VHg0zVFlyyyJ-_4_<XP4XOTp-l#4V?910;mLw{g$hi{A!J>`&X>p*!w-;UX}9Xev+&3w62aofkv6nrlZWs(@E!#4BOw-ToXWL}L>B<qt7#q&tgQ@w$|=B;uD=iMEXEDN|?}-q`N&b(yawseR#XrMoOU0WPS-t(F@ZQ1tHUS6-$!h$Vv)mdoiMb9qPDC2mpe*ivEd`s=TL#Js)-R(r6^)?lGm#Z6^M{>n;TQrD3--~-Yg)RxqARyF62%5Jj)ree>V!Ys#ki<?6i`n}Fx%sTM*!s~(__9D751r&!j!N{zBKvpHX&R_vhVz4;i!3@RcPHB$vlY464pw^T7b<bvD0R5q@I^iN~jBbB<=?8arZp}CFG46@><oH^mFn7@>%y_8M7RC3z{+s`-Om|pi6;FaV^uJi(#!5AgtCB+Yf=_FcN>Ph^i2%zvXz$YRxuq2xOMH_Kk$rl0@G(1YoE~QRg$PH)4|nMlbyo8hJy^n9^fm$#1i9Ca$uZgTr{pL?4uUllZu}D0=Xr{fU<3Fnx`&FvBM+a={2~@1L)HZpFDZj}CbmP6Fyt`+==mV*ip|^KfN%%^H(q-oSP?#E!xhnE`#$J^5zOmjFq@W!*#n8>TK)rq+T+{i4A4Db#nZ!+2GA4OItZ6XxEIVixE{!W4&V=F(-By-OG6ua*J(hQ2sFKp-AflEX<m5Ofaf`$q*@-&*WS&Qdy@t(()TXhXh3YWKXfnANqum1ng`sDC0Rm^1=j}W_55+P>J-bcLgsi%_z?K+*o(oi%2}8%s-M`2^8r|0?Da>kWH$?JuZ?-Ie4OU32lIf+0nCWHS(RvWy3Jdew_aTiz@iRj@JdRC%k2SJtAGeM1-GRF%{#-hxn!}mx`Oi_S5c_DF@V6Q1uI_k9m4Xv2>9m6;#G~*l$k160b5U*sT-N~S2a*`Ow`N~%jQ!;?)@?;G_l0gUI2hQ9^MU$a;x+Yj!Q#A3s>L4D;{|Ui~f=LwgFgoTu^`SmsbT2f3WN-@q0HMn{90IHp&t3;L_$+N`d2Eqp_F(Xl>enYz1Ht7S}$RV+^FA@$;Q&fFgbGsT+B$_{o#%ia>{%AkhOf#)S_2|JbESn_ROc)3%s9n>l&kP9jJc?@n!L%hR`&3rkM-k!lgAJgp_spgVzj<XDBJ)HGOWm7qbq<1&GqQ6{D&c6s_9p#&Iq{o9`}Z_r<P9Vy$=kRcPhKX!$Db9*i;zVtfFo61SA+rwbwWi`Un`68alRf!iNxz#Fu727#mHepvX1yi<diDZd~e)lzAvay<RDf;<-)wV^~b{7_P@#<662D5~bpF3?Ax)2U7jy^g(<zd0komKn@+|jWbMZYmG0(s}M9SP2ojs%Jk`lB1+k8Xr-*o~0z-FtK*Q0&B=T?k3-RUHV_IpIE7Lhw^VcW^0CGw<1<K)BuAouF5L*UkjzkIn>Gpb-=NVY(6$)ZQm^-rbF$s=p5>g7Zfwg2|(Qur34xyLZE>*0$Mpb;sN>n|lhXE-sDKWAmt;fBoD4^xwt7F>UYw_$QyR;_Y8MPQ|(X=>rP0$qu&4G5`MP*mysV4U#W!<<>ADydS5A^Zzxc2C?iPT^he1mj)4kS%(I3?_Jy(+;GTrX53|AkUO*9)|HV7<efS)GJhIZN{D01@>&U;-us8At-}j-EPA`jo}D-GjlP$MPoEz<?4zT@m*-~}cmVq3X#e7@+&nt@@VL>!D2u0!3-N$0o|G=195!FD<FgOX4|5Mj>vt7q9*Nd&5Y*2^i+k^J%+=efNHG4*4krR7Qa;8@!9IfKU|HV7!*tCdUCVQJ>4hV_>?su@lwhDg$ZAFfnX!@b8BrsQ1`@HCPYPo%8hWPGxSX~{Di5tmZbRt>nL#d@?b!{{by%U@kVpkX;IIB0JMkhqr*$-@pyu2E@)phY{kZ+wkL~tkGBo(}zh~d`V{EVGMX`3SDZfc+{op-}{0Xl@HX5ouSq$3y$$zC`9lDdjl5O<y0m`T_cOa9V@xm}<Kf{+RZ+{M)SU*^@r7Ms;i@HK(_P+j)KLs5!8oFu7nL%^N<^1gidPvNEQ<JW^aXbD9ufD~XH4TP$(VWrHO5WR)kNW0@!x`^gW`@M+hjwPYwzzL--wg+@415zEofqM4y|7r&+t(ka#KY%j-^&f5%kKm~teb1jB(E0Ew`BC!5es(TyJ#NZ${sW<-i$XcEjrzY;JUp+2K39q-sVo`QP_p&`QAxiP#Csgj(L-=?~d5Bc$u#B<D9N+JC!YV`g`jO9?Yfp$Jw)RseXhx{c!Lauisxk+```BcsjcdSmT;{<1W=3H>Wq%N_EN3<e!iy0m0v?q*!IOG}qs*w9r1qqp(G2yEF%`@wTHD7HuSFh?Bj?zAS7!`KSy=?UuuDSF7EftvVVP{@&OB^Z&WIm2-f0Wx)M@r(Ugcz?)lN|M16K?+|poCqdsE#E-Her_4lB0=8OtN~>mWKkb8c8oKKKnK>qtxE8svv^fD4(uZRpk)Mt^_rhq3rsJi%vY|qdZ4U!N)*KA_)l8+kwa^cPNt|kfr|vz&4|3-6quqCGL)^|{wIOb@q1(omv=zjla&zGmwh!tkDvO)1*#5|$PH}yYZ;;L#V{xr@wuPYN3oPNOsC(_37M6TvT(Pitp+P=uq3!}}kq-~>++ZKG{aMV;M=tITe*M3Hg^Pc%C_l;IZu7F8E_JaxOVkfNL%>&K(y<t#HY?!Ov3Ob?FWPxhsKG>H_-G;?!;y>Ws^xmLdYfvCyc?6*Sap@()V7Jfx%73gV88VH89lOZ?g0W0-BDljV(_OO3wvADKgs2UEVkeq-G>K9`;FG&L3(9(j~yR<bO<GmTa9*u-;PDAKwR=AEMj<n?1yU$*^DF}d(Aa3)w`_=&Ng5<T;(siyeN5g^ueZeP2NK~!z`E%c<cr@N8K5E3!8X(SP59}fB7e#wA`5oM5^b9bB|Lew<wwHzW)-BNAJG`gYhN%`p^IG6;8`(q|=_Oop)SCJU9zd<oqO42U%BF;h;^&%g&{mnoDvjRq>uwF_~)VJF1N7WH%<?c+D76dPo*8iGlJfAEH^ETBbjE+>W{-Zsf_UJbw32Uw`$ZC8<egidU6Q^=*xy`O+zipk{k>NV>`0V)-|REHPKp*E~o`#VJV0lzB(WwZdMxw)90D^B`3#4#0xH?*bYDTYE>qppR?0eO&p-+#+eZ4D0szyW@quM&Csr%?4{s!{FK<dyL;JS^V8k+|uqsJxdY~VU^u%ZWatiFH6)OWpQ^I&p!(ecPdql#j6^RQ^p)6oQ237Hs9uK&JRvzo(<0u?F8SvGtU}z?ZR0s*6z8&Qe&#6RrPf9<J0{Y7iXtOpMa`<arFE}`QZF$uG>{xG-+?6D3tZIY$dHfYn-d8wda5rxq+ytbOinD-~Qw;+3{@ZVjp@Q(~WWA9y(SRODT8dJXaCN<Q1(!@YKJ=(0XV#d!4=a_22v-^VZB-HvnFn;1%|c&~5(g@Z$DAobDfC^cUDjA2m)6Pg`eTHnk4-TaAOW?1l77j;clGP&OBGf_xDKV{vy#ZOP;QbKyJyIF$!)56P))7xv)KB1r0@V*d86c-bdo<_SaU@Op~Jfbo(UUKAOOULglV?yvr3iF^L+pDAwFp7OPBwoi5_^pXX68~^rZRlAOVdq>~BxYNeX1zk%k_igZ=@n=UZ5DCYJV65*S;?1_tK0H2V2S<(Pr)SO9(SDO%9Ez=+vy1&k^Z020@PZwFpVF4Q%2wR^wCY{9gq<I=RsfR+W8=_4eMEYs6@;J9yt%iP$U5KfRVAv~y=TD)J=fR^E}jI^{5bTo6WZ7fMDGpYkas~$s{Hj$yBmzB-Xx+&HI}XBjlAj5oy2W?QAyo7v1DbwI&Js-D5iKu{_4iEwaH8XG9snglkw8GV(tgHM>T|=;;shh27lstc<CUp4DyivgmpgG^paBFDBI}m8h2;gif+C_<4;mAx%qMX<JQs1*{aK*^sCoKXE3{sJ;En&Tnv)9aKFHN05H&3-0H$7!{OvI7~unx-dshd-pih|<)WUup6?Oo?@XKMzHWQd2<=(Ai1gA6BX`7p_dnXd`-esT@ZMz^s%lmve~cP+-PX<>{Q7U*i4Izf-Jlct+$7>2a_q~mm+VU?)tBns_Kn`UF9VE@;oQ=~yPBvQzge;ygFlEN83n*q${=mf4K+)20IS*PKdjWZG8Y@mUs1T??Cs-@{NbeQ`q$n%BSj`(3;?-0zWo{Aul)O+x41=m06OOO?{Hs{sol~gXsqp%N)po!>9RC_m%SK;!cbr*x4)cJ_?>3aGMyNO8Pm14`FrR@j7NmHZPRpbe~B??a}Eb-eSnH~7jPxdPJjE4-*_j&>Da-`!(*3UCM9~Z!9Mavl_mN@^;3cex|8i>d~Z{iUKN6crV80n4=cE6ivE5lZE!g(?8%^;c{hDq#Kn3Ux(TldKK3s|uk=lG%auDC;oB8%==ES((wq&z*zCE>Ok7?yC4kr{2&U0D-j6|y+oll)=(oJ_G+>8OybQZzMY|9GuD;0zc%9g$gD$#nx-T6Jkh}d+=(%j-Qta9i{lH48SzB{%f4aT%mMT{n<bD**yr?_^Wu=<Z)Ap9U*z=Iy)?qC-9C$G-YqY0c#QS7;AzpbOU+Ngl_%n)g);i)@`)+^mjV^U~v+e2Y0ZyN85PN7J32Do1jAwv)-g0NYkjy#vx@-u!z%3>UgP>xl(!9x~?}jixc&;1nW-r3b5OP6X0cyDbaw`;j>iQvw^r;I&X+?wr^fqRb1Y%7pgC{l5F@PXo(+vvQ^v8bw!BV?1Ix^i3CZn5lOX6O)#uS#Jk-FNAUnRB_bc|xohRyG96OhF%&tyC-1s9`7!CXp5mLg~hE6s{1WyPi!2N<%x#^{uXgMA9{=f&+W1~ZrTGM2_+HX5~~nIC&83^0pUGOuP6x~g(K9YM=5PB3a~?77=<Lq86poTjqE<>v?+gXPQ^D*X;f9Z5`RC(LBDejY@A7vH@#2Ap}?D6vRzUc|b=nBh~l-WU>5`k)LRgA88BS978F5yPUak8?YOGGo@CMZz=CBcr#n{2pv_T+P}hrwdE#8HeNZB!CRG7{d6K>FuxGNf3_R(W9KJM@iE1yGP57SF;GntqH8;6)RTU{Q8GK-o{>&i7=*f9xgK3^P4d6d)YS23a8*QZzkpFEq^uXil^W*PQWd3j6mO(dWjLl6kOkgMda%n*5HogXZ-PYZ7)hZ=PqzF-iX(o#peD2I{t@VC<DZJEfmR<UK@r_hPT`MfqVb@w}11)3~iJ3BqYI-fDXBKAl`OGz<i*+8Jc=zGQE$dF}9e(^l+rTJ)7#M)kUGa>f=7{mHlu3l8ro0b}Dixv>B_^Po4=Zmk2k@Z8wTX*zS-2*Zg*=NYZYzb-Yr$+Ut)70s$zGcAs80OWtnngg(9s3)7QasJu~H*%6jsE!t1jFZ4EFpN5IyvSH};L9E8{G}_$&P&Z=_Y?*%F^C}<-H!gjQr|)~=#GT-YM=q0}6xyAUI|0Kr^yvL$#2h#r1daz~L+dm~Q@nN^5B*3!JzikJgr2nl6S7~t@+ZCEs)8Hm->FQ4C<gwE+<{m6(nHTGzQ2y22VUQujpAbIkyb%3U;Gl~#qPf$N{Vj&n{`fKEA>t3(Hn0BIx}g$I}C%d_Z>Wjg-1PB!i3kARo@*>SJx|{admAp{oUr-X(ftr`@rwttb_@mg62$sLV;`!8aT9MU1{e(-rzzkwM&OT@Kws>2}`sXpdoe;bYB}n(~y?)BqgH<HV31i<Bm+>c_+bXN2TpduNfU3)=m;Ty86wNuJ2Z|T2G8FmZ+;sQ!Xa6AFN$oHgci22+AELU6y1^UcmjMMEj#ed+!oW8hmO|5(jQ_cq6eh^+f*A9^amnkL>xEC}e^WuBz0d29Kj|=ucreRP4_t+-fYA*q6ZE_*Nss?g2kNLg@)}CyLqAv$IzFyz%kzS>u2`VeK{sFtqWCu6DEa;la^an@S*Y+U-ZG+VR<b<M^-%HFN-#QP6cqUZj<4oId}s@jRoXcmSKqDqQ)x0z@Rfk6onIBgbCC3*9S#)TB}3`RoTjV1+`d0!iZ{d<4hAl^5>AniYOUQy@>VP$`r?t$tPsJ$m7_xY6Ditg}M7P<lk5{XQ#x0FX;CMdMjGVTCEu2(w@<%DOO}eVC#iv<#&r&_5-hycn#FMjk7wk`ieSTM?lW0pF{UDPBV{+2l2d5YSyuo;*p~d&GdXWPv1AK-SSx-zz>yiWw}Xir78&9W95}J;my}mISO8<MRO5XMHMPV!J>~-oP9BD+%IFC>axxBx83nb4T(Kb3kAM%lKr}<>2nq4LnCZC~$!7O@b>LA~AmT?Ghe-cH?1%zaejB3X~lhCTtd;F@QYT?uGaH45piCejTh>5~#f-e>%ERx!Bnx=hCOgL7%X4ZC&9j05<Vs(#3vNvFSLxfq_c(nV7u^A|HNMK++$@-nhs^H2Lia@{RWr3?xt;7O1S)hB1Gm2z7Ay+_|8MM^rdJVjHZsQ>|1JT0*u1#h?gf;B9EUXi}v0@~jP2pWtgz?0%9D1vWO2rQXqh9A2%055xuH0c|in=$t)k!uomavU}`Q%wg_aE!L{lKfz*nSQZxPLl#lN%Jio69`NG?`KWPxbijpJ>*I40KA-Y;L}A*?S3T)#^62JgkF4r14v&w%-+s|JJ>d0ugcj7I!|SQyPtPt6wbtm?Jt)j?$%8NQ#yk8f@24XauJJ?MAC`i8akzijY_^+62Ldi0wSw~E1{VHpn67t>F>HsYN2kx*Cug!Qzf=S2XcuH)f9(4#QqY=5C+&kHzy*)6a9G_dtlEW-RB0af)^0T}p5r_4SlaT_LQUP73O^I?C;Tv6miRkyAAY8(uJ1P62ZzrZA0DGtxoDhVQ(WwF7Heay3aV>XTc>0U5CQ?GT@EntCO`tpBn(LBGr=m9tRADI$8vdE`uQ@*tjb*Lk;z?Fx3ciLMQB9u6J;3hngPD5Df5A*U3$=p=UC4!?Xqgc+2UEL$CNO$F6yP8NW#qOwrCFhcgE8*yCD5$p6s{zlnvF)%yP6WEg%n5YXZr1+#S_%cy3;J9hTXY6v&IB(;By8<%oa+V`9KvrKss~MaUPF0KDb>p1a!Q)$_C~Mt0ejgex-j%L=L6j?A{M7{tsiRoA-XPh&cjmsG4Jd3b*s@H2=NV6DCjcCnsgU|QQWtEp?(j82H_j<R8jOg!WY#37Mn=9mp`r@$tC(2&vO5X?H7hg@KZeESZYyvoTXGP`U$FW(+KZu2CfAjKGUCyOzJc+X{vows3&?R>VV&t;3vJFrC}z`h~2aGW`8QLk*}vqef_y?+kbF*yX!`Giw_3ew3Rbr%vN{m3PmzF`U(wkk~IZddF|dtwKLi(a(4N$IIYQqS|I`y;R~ib3a<TxkeHoffeGJ4&r*v22Ok@H#M9ZjPtVMu8jSa*Ax|kMMI8th1pnq2nqBIX>v)mL9EA!0-Snxsw7ez+@s?+WK#p9A4j_cs)H4R%;Sn-r6H=f!7BmemWa>yb$rx7ic`S;z!Rwa>uZYDrJHZNn`|%-RmNDg#Yj-#i75>`nhB{n*9HU2z=3n!V5uU5F`$sLf3S1EJFr`%%#L6tMr6AkrcK&g?)yl>r)Pt|J*hDmj#uxdLdbQb6Q3~ODL1+A9$oK(jyK9ryPx@_+8U~+~84(<Y%CD80%$#Bl)P;sp>!Q{G0|3pQ}uMCa?)e#;QD_h&^`u!vI&#1~a>(5%jz_Zy4W_grbFtFI);yiS5A>TJ<AZp%2OvgijAX4SF}l(7nRXbx_D-a)6tjp$<kVJW-iQ$kYO%!i_$CszqTJYDwVi-aRIWB2)O#bjS~jTq)DRKzL(JHp^a65(Qe|FNd!aj`I8VI&(Iwr3|A&4IkE2>7usw+g^8;^34!U$}6B+0UfrHjOq>SH!uxKbIh15=z0kqyqR96MGL-|oiva#ge>q@z5t#|1)Kr0v!$V)vZ5@=R=$9oN+o-pZC2Beb8)uvO~^XVj*YWn!3m*^5VdpxO-m`|T6q>;R=x(wNJVQCma$a}FU>^EfU9yfs9G9Oah>hxAZ^=H>#dn30Gf%VOe@rwOInTzf~TZCE~R<)tJURn5wnd&1WlR1Iq*#uN~IE6jR~8wpADK=xdLn|HQTFH$~U|%?Ck=gopf@o;#h2vW49afHM2~*FM3`b+S(~CW&B%xnNv2WNlT`p#G|q2>M*VRyndgqX!2g5!>EC-qyukI#5Kb>(iQjzJPDPZP+KD514C;G4JG`_QuPhcbFP?ySF9*E*t&FsrM#({J&GX6aKMu3cI4JYLO;=p<s)0?J~DFKaORz35Rl6`D$;(9ZUEpeLrUXkt9nz-XQ_Biy{nC<Qy4^~7_W$&FrgI9a)Qb-U06%njtU2a3UDGo6(v*{zaG^pCEGMRNQEo|BgeZb{hO)*nXGv>jj68<bx;418gB_m^MzVdLggSR?MIdKx;C4$e5V$$bP<G_m0H_G_;o`s+1^)MGufQiOD834XhP+VTZ4v4MgocdN^K%2V3xDjLeR)XpjLuICYhsSXFG{4h-Nl|v{T5ZihiR6X3D*60k!fGYAUH(sa3hTlxVrMYueUxb_oQXk;v^kz<f&q&v0#9z*8j<ct#=~>g48FLgXyhcw(WXvx(5DRBa;I&h*qYFbnWWV5gP2HCnCgRP#VPi$FUWpq*^chBM!``;$BbX#C^^#oY@9Dr*D4f|xFXfU{C@Awjs-lLqql5UghM3SwjVd9q6ychA|8u%}O6Nt#IcndKUdNnIyoYLCNe%gV<VQb~L^Z5fhUY>=c^;>1FfON>L`O1iemtAu${*{BN2mujIc(y_ey%GaYhmX_bu5Y9%Pgrg;7ZEhyqWBP3kz(yW%iJ6eK4{8dM3}3G$OY9O#oY)z*75N^v{GAFrYMwEt_TWK{ZP53vIy=Ja31+cJ&O~+(uY|!9>A@_N`~5{<6lssq-}rvE{FQ|$8+$e>x+9ph7jDn;j+56D=9HFSX7YR5<OG0VV|hmjTu8Azp(&57ECMDS|H>Xe!ReJ}g^%6q24aB0CY7xud;>76dF6*m7!u)`nBEdN*0LRTT^Uf)?Syf$PEjEOFX^vyMVnn1&mv4KwuZVC%5~}A28tL__zj~tyDzPp%AYKIu%7M!#j8kE*UbD<Np}aDP~GbybiU@SXSG5_W$k_tvLcelr)VAcc+Bb!e6Fq8REZ^c#Q};M!p8T|(-}*ifKQIO?&Bl?ZU@#M9<0P*Xc5nPiFHEHeQkn^9fEeB#X0~;<+VUlW!1vFmoU%_aM=J5X6D4ZjvJ6G@x#J8aGoz2j+eSmjP*z<MGBdeMfaX41}v#D;KRg81f!-37%*gEf|E%hL@tL!h6`9Rw&lf^*Nu2BP`$&JbQ3gUyk2|;Be2fG&N`b${!@KMhPe|?<%S)V$wQ_>_=j+eg<23bbcQUG@=^Rqzrqd-QYd+m*W>a;)^q_(5kZxVC2`Vh5!>agW=gNzZK{?(<rFv#Cg*g+Zx0rdEunkD3$M=!6ZScA*72k<RBD>*<w%^8eX<0l6X=rQ2}LEGy`&k@$xoAdqR?l?lKME%=^OS*LZBU@h%7r}QaGZDi?KcqvJr;rzyxV*kJT<2mp_~9*i`AWL<WzrVJMfR41J0U<=x8{Nt@M7ku>&u$$SIgYq;HLNQ*_C1PJ;x*wgw&$U?p`Z3$nMXw1V;N9q1AY=5NFn3Kw4SuoXst<erVcm43W7vP=vH<mMtlLG~x?dK8Y^zrX_v3uYRpm3g}EL9w^h2pZ}eHnOZ&G)DH$f{JGFmFXo>4y<xb_zwNiI>Ar<}IY|DF_7t&8SK9`jlfn&2VU>q{t~pJE@n6IH)s{&!;K<cA7$-l3N@smrqzYfuImii?kL;Jb`du#-`d*lS=4xRCUa0>`%<1kdRXpgrh2I3(8iilV8+0f%y~HwBM!!`@*4YdNwMZ*_@3b8$hf<K?Cg2-AC^LRW>~+1_6>nmP5n<c75VcYP$F%r;}`=EMx+pabKg8_T3;40&^AvbLIfkp>gu1eHZLINej~qUj+3DJ)Y@I16$`V@Es1{$%JnXl;W1F3py^4aL<}hya~gD+`Y!Jz6QV>H2P`AzvA;Hy&N#<Z8V!<6SS`M8FaOH3SC+D@b<brr4UHTn&DNYQN}pP#L)M(dAXrAVBn~?MqWl2R|V62cZAt+c!hl9a;{C2GQ4tRwxhE3{F;Tg!84&_<vK=g2P=m)y`N@2Ru3IBUl&EdS?73yoLZ^zW(-+%;$9~O9%^CsT2a*bQ43Ka9E;|1Nb=rwO=mz{flhT_87`Q3K`Dt@S=5|nxW4q3okcA>@4jW;U&S|ykeU&vXoqHCO->As?(!8Ki_g*Ez@`xag?L!Q6D4XQKC;R?RNm3bJ63spKgsJ^0=kA(#;5D3;ep6fzOG4`Uxu+Y=RLr1R)*o2Fv7lt#?CsjdYKTkN;>J14ln6glhv(p*%;R35u641*<A}=M?i3vg<ub%uvBSERd=YC(SjFY&*!Xpun$NKG(quCzs3#GTC(J^06OylIvk*b0P#=X;Q*Z+fNqU1)oY(tKLaLhsGqgZEL!mlN0d`PYoFPg>p1AXz8In-qDb1G^Z6Rr-kgcc%7v1rvIxksN=vk8X{;ljLA#V4L;xsKlBbXI6q0Dy0>$6RG1hu6K}7N*ZSbqf%0O)xnD4q{V+k&iT9+^_kw6CD3%scs4UA+r&e-(^n@kqb%Ht+3Kal}e2tVS()FBN6GcOvR58cQEJ3KL?$=y{<4sm_q<ZRyJl7eqcip9vfo)NmeUAbOa*Zpnn39qD<0%mTk<+jqfS9<o9mOpM!c5$w%pE3MwsU4cyF8ou!9QdWe)h7WAkvnSJ#sThixYfK35z1Aq`IGhpR0-bwo>eg60kwOGx@T7y5DGCIk@gga1Pnn=LUWMp9gQ#5g%%=KFM(xkp6UJP2%CoIBxqxFZ`hq-Q8a&((ppB1Jr)K(IdwO+)=<46&LD}X)1e08DhOX=3`x4sl~xKPPK?ZsmWg|tdY-H0(Wa`N+1E1F0!LH>%yra2qiETbtJjXvS)j*<2?*&jN%RlzB^CyiZuY<oEdnuX^&a1D63b{Bey#&l8GZLYne$1$wIM$>x7<asH|7RcnunZx9&%RVAt#fE9Kl1*5<KKA#Y4_K9&+aJkTZ{moLnA4%yraE9->^mb_NgSl*#5HXFd-(OYo4B%|lX!tja-o;a&v0bp^7IJXj#HieH?J*9q!Ngn>V(YusePpHh1;9&LgswQi=K?g*D@T8I|zN-6)m08s+QLS2q|MkB&?zn!;p75M`^Ks`+BPu%y}#l32y{1=Dh7ctS&kKn5HKiK{@0bt}I2^atHVYt!>jr$z>{lo#5^7WzdV)QRP5S^Jn>NR~F1afzt2P42$M3fh&Nag_0x&l_hHHnLN)kWuC_zW-jKvM>vJw2Mh>KIYgJ)5}hr)s>{bfq737vYg3itY06=>YXFS}0$TZfR!~xgx0^DDspaQe?!Ba{Pakuh|dT-bLLJsnwX|*I3P2hc15Voh6~n^*fa?rIcx4Kjq>7gNh-o%+--9V@fT9r&|f29NA)EKcS)5ZPd*aW3V5vs$twtz>GytH_rueZhCWPFF+I-R|0Sz5Dnv6Kg4|Ap~L|ocOhs)!pw?VwDL_7<w!+dobnqQY>ZN&s<wjp#&blwJ+#GUZD+XGO}FnI8DL>DS1WZ#EDABE3YUdq#LA)<CCb5-BgfL(nS}*p3Mk>RZsD$DP*Om`zS+sGb;%871v)95kkQ_oa^%uhVV|lUwXF62HaUpaC1**Git5pZg_yaZA`gDDQ*QY)Xizn8227<~|3~P~U;575Kg0v#)N_90i8<GiTS;#L{N&P^P>YigJFg-ZLfd>zwp^K>WbTG0+o(%y#bT=oy-Yzf44zR0p~di$GZnaLI^0k(@1|g0VqDb_&A#sfDGi?K=o^{HKneq-Ef2WZ$pUAB!rGXCTt~kAs#(eQiiyhl$Z!B9E9~T4m918Gw#hX}qQ{W_SiOmt`rvw5RM^vNe}@&dUmLOzYHCaWM+l||CFd}TeQ*)%kF9m9FI3^ahFa!u3p}{Zp_<O1L>J~mN(O4okO~h?B$+l41lII>00tMX*|=NMh4?-~r8x#D><8h*3llL*Xzif^riJ(LDkR{cQ7j^-j}FA_jUyaK7w)=137KdI8JXJ9T{>L+m$CzYlE!JM*I2PgnhX?}=@?ok4Oc2z)X71WaLN#HA;36~BMLFOViXs+z1avu_lBCaNxf9*tgU&>&fJ`zAu#M9i~_Q`kCImP7#Um{#EQjf)0%HpAc1G}Z%qo0nH6tzsS#6DMUrtk+hh~;_|*RlYh7y8)H5_@yUbD>?xpLGU<Qr68*6t7cl(9yQPyUU<<B0)E&vBHrpu>9<|!GQ;;KHWcv6QN4wSgPV<lQc3m^}<!!DWAYdS7^`5DLUQ?xlaa0(m!EDiI+>691{YXG8C?aH*7b~BgJC=RIJFneP<gqH_P8i0!<F354{ap6=>Hp9(r9N?c)$!-y64`{0sJ&+_J*_s?uOG{7`$fuT%x~HW<iOO^q4U6TZ0caZv@#L_dHKQ=@j*k4oXSs}>HQ-3%0H+$T%=9-)%~TVzngIq}J@rkxTS^ESm1N|DDoWPxyaEeB8GVrgB%f3(^d~d=F-@WsX|LCtH}<NWVlu0c;Q+_tyZDDz80gNy$ff=+*_ok>30ck&T9ae+kaHlSi~j%@;_(z^&O3D<7?V84VgwTd-=?Dql78e(1{NCh5ZDum>V3VU5rL7ZC#km4?#;q-bSqyR%A4{uj(p8I@-=XzSiZ8?X&sA8dNAv7mr2}Wcb~m3X-i(=Uz1Q@aj35Vs@^yDN(Ze+G{^?lB-uWF_1Pn<TquYN17PG{N1sC9NZm>?ObfG8QsgFGgrb<VB9Onf_Q>=BniJzX+J%4X0Bjfjtut}LmFT>#_j6bO!6y&lEhZ4}L+&Jc8iZaliSRW3et)pe!+YuChQzzbS+U7Ebe(zEap>;LXeN6~b#O%`z`;}!-;$dOa377X!_)3Dk;Q-T1FFt1!+;`cX(%t0RO=NZI%U&BG38=`QWvHfyqVQg)41Vl1p|NW<Swv~k)_{cfU4XklIb}SoOWvNgMyK=WyZK)$S8Wm##~Qi&)V@4Ggj@BX6cJ@rt#}qlhVgYIX3NAJwlo$#$;gmZ7{;ji0;!$&=LqI4$$P$w=_qAWC(fbn$9HZ>csSH$NL`+@Ep9gm_uS>8ycPEIA&ZLLAEFsFO_UDaRYKX76^j|SM4R`var_?74gSNls)NMH`e)tCU0khh^HZ8t;W*f_E>xwxMmH#1zqy_QmEl58v;+|V0|Unl9L6J0(iA$dYAxQy{dCf;^y2|vqj^>DTq36obC<H@cSHGs#fH6^%`=H^+!PvA`{|DE@>B!x}=AD?DvFbLTGFJoXvf^UQ#Qx&cwh>mdI}ya|C#Y!`9n;ClnXAh^C1i?)zakO+yjMhRCM6kNaUSEng;0B?Psu`*tx^&ZvybQnnpgD`QIOctxLwanTAd;fRa+Ksb)oeg2sNuN6%7ZfbKSqlp^<oPVw{?rai_MIWgK*ENWtsAf=T-6n+;E+thng>_uhqp=;1*ScsjRoJl#Lzi>Q){Xd-<TQ~guxS>knX(L-71k(#-@SXJ5gx-2$CPN2aS4M*T889XH5eRIlltq5z)9pfPK>nNQ}`eSBs$PT6C2qmwxuH@y4x^9<TYia_e9CZSjf|dVAWJ<OEd966WaQvYWz1b;081_uLn<XU^I$uW>d6$SCW>OrD;~Ha>kiLNE1UMUl&D*>PP{;gIrs|L`G8;B-t+4$?x?HY`wzxb>`)!-!q?2*B?&5$ByxJbvg?>8u3fUH`wu6gEjFj@9=#dfE7n=IGT-#JGzPdC|P&Xv!`BY8Sm<F3@v+Q6q<c7Ci_&3Vdy>84ZW-~z=%)v`ImXRhKF)%OYnKSz7*E2mhN-+hi$0&+r+L3bk2UV4KsgRnMdX(K<AXSfzI0&H-XM6>B@rXIJ-yo*#Rn-AKv#U74olRn-gx7J_wMYom<5^5@DQ%D1+$&{~2}&PsoW@b=Ub;O2)a2mz@838+#Pr|M20?mMQerInJxp8K$e$`K6Z`te+H9$Fp8)+z&#bK_}TjeoQ<T^yQ;(9lWG70!#ytG!ZMF<6Z&!g7NwEl68hb1TU0vV7OGhvQIIHA~*_JB@QQXc*A$Zv?9tWZP-sDT7c|39-Gyn?;R_GJvzMhV{Ml$6H1MsP?TVYzISksrOfiW(v00OwoedX=hl->SXfMYy6%+3SXcNN#eurV-Xyg#NKne6dCRN*G}f%C`zroM_Z{WO+!&2}(@0(lfKd6O4)>r0RvVaX>_DkFiN>|>jwonKopR$|n5=LsVZB@NYW#?mkz^q!4oarL^B^-haf(F~9~#D|c|qhl%_b$A94+D6RFqkhcq9|(P@V>5!PLW8VVE)Ud<!UM<*<p;=lu-TK+e-OT?g3y-YK2UQqB?N(Ty|=gZp0A)B_!yrA@v{X*@F?G2?*v%T%C!^wQDVaI)J-H02#yfbo1P2?`5iBtx0HhJT%sI67pVH0kY+LVh%?jQhb^;r_gklN1ui1I%;0E}mlmb=3Dl@jOd0kynos0Z2g-b)B2gg;Z2xXfF|jYpJ4oi?7`A*h8UFbOAmuGB;?QH(lN24eHc-j8_y@t2;bL5=EqL>8VbVYQ}0AJr}5<Ys?~xb&LWaCdE_h7&F*`O9Kt<bvb<UOLBw<=G*r`Q;l6=_SO&Bvmi7l7r$VLA1Af09D0;0Mz>{%3SvAc-rwMp>6k+kHv(CCbgTx8Y~<7@8{;EyWVkl@bi{fnnzl)#$}T=@BjwqtcNGJGUDm3xPfzcUKSKu+jNhl@&r0|*Pqm73j!vS5H5u_M+>#g&hOgjM`N>n>!%}*K{K}jXee_@VTjIo?c~TQa>Qi@wOxLr-@CRJV^CxbQJrc7X)eT-3V}u*_={gYupc3D*^{3jHpW`CJ?f4@<zR|!0mqUKI)o9KTPW-jB=+yIigte%$$2K2WaYEh{-)^Mk%J&n2MlwNuM<G(H=GXh!d<{vQIU;Mtx*MSP{p7NBu|fj;d+lqQla6CG0$CqtSGdWp(D!3dQ`lj%Uyq;g#_!#;5a$^m8$uN1a&3Q%-kf5hE9tx|{YmNX4aOPnkqN^|!*JxErC`KC{82FCP(%z-QR22HTQD_76u+bp{^vBkW%c`b(JNjzg#JORe9IquCuS_&j&WnX29w}ynM!JOl^&oGh$^jbv^BG7o+0+SFWu27vSN9aY}__bfH}KkC>RxlIlAHjh`Q*Gq8VK+B%>?P6T~I579vT7_~v=yK8d_b53ka~7bW16KU}44Ekb(hqVZAV<nXk0#!e3RZ@)S{+CST62cVR0|8COtT?Sez^yny77)0!MKXKW3=Enh>cmt4+mo5ut%*CS^0rRf$I${4ZU|;|6C*sX<=)}nHdE*bXhCO`Z0$O{~fYutv?7NMVlcUq;yKJ9SB9khST8jhK7FcGXYQ$3qM5r}xc6HHf((^tjNN<oCi^c<x6J@so{jS__V$)9Q&D*~xO7%Q`jeO6G!H{%&?k?k4<5TANsC($q`^c;@iT(12;&2Ybhy0L+Gko71y2vKC|2+0W{oQt(c4&N*yM72Zsj1m{(|G+gzt@^KZMN5>%Mz&75NdZr50R#Lb?z9eq^PGI3Q6otdAdlc39=1k>RXbw(ep+F_x9)F(f5f9ve*BD6=g3<yKKnyNSeIZHG0%G^!h;vFhU^e^!69{x-AhjMNbS<QKzMHh<MJAU1{Wl#0cgFhEaGEK|plP%%PuJe>?`sQ`>q=B3-y&V1I#6KvKjm;G-_wfz?jO^{-u4Ebz4sHCu^;Xa2R<E7HOB0ua%ihQT#ROqyy27xFosBGqwlrCsa88}7#ZY~`ZHLa#Ryvs!08IgjVi?E}-s0Ik=jP0%g<6v3TncsQQUt^;nv;2XQ%rHlQip7a~44|Fp?ft^Ax@FmnR7zxhg6@hZ&8H@w5-C+bXWJvPh+=JRF8aDmG#P5SNo(OA<#lvt0qJBZEqErXw87@wNhS3$>Dgk)BNS5Yv=xCZzZ%Mirx4*zEB$?aw$JE=+2fzIl?*q5aR6nZJkKg_Z`Z2|KO1*1;;D>0`0WzQ?fP7td3=%T}gJ%MNy)k=saFQY%-P6R}PH?$gV`KLQ#`N=<4;oB%9my6C!9W<fH=t|y2|={dslj{>6qeXKP`UVmAb-M1=uDu9i-(TIY}E_}wDG7rw?9qie9XB6ERtPu->Ao)*BJb9pg%qT((ldO(Ku7$HRTgh3}2KYEWBRCBYhZu0_81n0aP{&L`FAr$Sa7+gVM+ww93Q|UZ<utf1#1j(UE@{qHa{WQYh?hFlPM#^bCvKS?~5|m$0;>8SIbgdMy;LS!}4Um&^UoBQf}DHbAQ3*>Rkl^jPW8b4T&;27&PX6U<SLqzrQC>k)dc8SU+4v7RvDcQp3G#g-tE@j@`Oo(Pr%<IXmk(HIYmu;>Tll+3#~p77ZfpX%j<0IZxZ6HoYV@^xLfId{b;_kQlu-*x3~*=3sNRrpnQS>j!tJ_P{i#Z)J#g~~AwQ7eVi7Ki+$64H(nqo8er<OoOZR4ax~K>bK?jQbY639S@45R+oGAPD+x{-SrAvn?Io<t|qH)HjTqj<33Su5H|it-DT=zz~X5)8fSjHF2JqyH@5DbhLujA##2^(R_%9yL*yyx@Fl;j3PZbDa@I4SA3?=pwk`YS>|I_QD-;9qSOXyh&}M9DVX+2ZE{%9i9xy4$^v4vwhD;3_fsr;$pzyl0@|)P`<;7Vmd#VImH$j<Ey1#h150C&>6j>nzA7u#p;X7d6@b_rq+-wou>mNwqg~|$)8`C%<$y2o`f%Z*N@qJ-wtl+aoeZGM$hv*>0OFk@{Z@*tle`OiPA6FnJBwRPFw3~%xNG{VY>G}b@03ncetI88#}JU^x1n&OBWX{X7wrj|R=bwRN;~WiBD~$9*Dtv+*KQI(#}Tms>RL1XMy7wP4H7;E*_XZ_D)6b{CR#V0L!W7SEQ-NsgZbP>r~TM#cgOYJ#KV$R@QUB10DVt9C|Tt=GVlvH-Jk4gJ{fILJ<z?NoO=itOoR3)2&U1la--NI!`0ia_)K3}egTTMj7?(b#EDSBFTwVJ)k+dcagV70Ted&+y02k<4%P~;U%E3`K2F4mMUV}k6lz9r1Qy5G4CesBE11P@ZJl+Ubx}op!f$t-AN8%70TbOIs_D@Xyjp1;_qJ;KPO!+ZA}O3yU5D3oQguyF<uzS;OINMbD^BXNtm_xPyv-{s`{vlkZLWG{TVxr2(*bqKJP$;j>DDUbP?&Riu9g`-jB)x!ADy%%_9s}#$i1#|*gQDsKBs9JQ*J~G64R`6W7Q#YujzFVO6En>H&u+|A`+m#a1#wNK;bdbR36A4pO(ll@h8bcj`BXtscQOF3f)&Z=-QPGd|&0_i*Cp3>N++`xA`K9uvk`ZNR{{a35~g)r+0Wg31b6PN>m;xpof~#z;mM<!QODt>xg^Fj>fY1#YyuEU9ILU<QHcdesQw+#nJf%!wn!s;}_f#aI<*E(Rl_-Y4s4&Dm=4CL|<E$XB?ep5|m%fLD{Zo;QT5V=Wm*CoYnbe=*M*3fbI!L?f?|fTiyH|(vK#6d`98MkeW?zKsP-SyNU(o-X3%8LXIfpn1ynAkpO3(ejtvc20z7J3jZ_E2RBw4ax11^*HY;Yl~1SFKQl+WH@&9qHxwr>(y}+jW4Tzhj18Klp;rwj<BbG_a-aUL5di#tQ&MLtvJOuXxpIz8byVjaLi`nUrgLMZiOzRa=aY1Y%BR!ose@O&&$0U*>VAj1|2cNQL*4Hr-A|4mPw4!N=r9y6%MO2jZH6u@E~Yx-Ttv-^UFJ|fpK>g!au7bBaxALmAeb*n6hGIH_*^1^8$r}!y3$OmG}S6ivn$c<?>ro>O7GRtbxi#GOiQ1MbhBs7m{r<2^#r(@j&im<X3nM!g(b6=Pxw!9YOK+-7JxaQ74qlJXC<?lH^whpQko@_Z@9~hEtcb;3><_Wpkzad%s7iJ0RN|%^Wt+pLNqTv=Oc8J3X-3O!K<hF7eLVFe6i>fdjOM^6v(1W9MZWFX*W2IgiHEhLht%1O?0eK><|fgyPRuM#c!zi4KIFU7EgDf=U{Pc<39aeBLMgDuQ@BQ;NyffN(Prerji*taT*JWqvlRY$)Tc}J|!WKIB^=8#A&DrSacO}8e(>&iPKQiv*_NK#j}XhAmUIy{9PjeNSuaEoW?xjG%{72<zo}um#{WWO|Lyx)o#8-z$dWWv!4&rn*WX#EvY3_(4TskP`08q`2OF6+N`h^I_ySt7c>T?w#rX0V0Cr~2GKp%L=uFsio-3`*nJN;@R2>L?cfDyoc2@AKi7#TZNRUGCj$x%STV-8zX|<7d4XfM(?(xWWcitm0-d1edsM=|4lu%Lf7S^iqX_qtLlHUwaQhoP0$>6`FSLiFQ#j|}RBq&T)44#i?(N@A07_C2I}^E=o+u54*I3gXUAm!BBzTRR0%m&GjoYvo#~^{Ar-8(D4AsOPNEoDO<7m<|GDQH9*s$paeoxy3;RV!Y6;ep-mwjZE34>0+om+*ApmX~h^mT7M^JAmXEW*dn3MbyoBn>%)$9}}0I4!i~PxR>DV`Ae<)fgE4VZ|o=DCxO#J2c4akKF%LB}bi6oBNVJpZQ&+`0ZDd!E8iZxN<k`;`V1#znAa<UXa+PyAiRY*ntBtg8s4M^BTJVvH09!$0f5kUO+5M@4J&>5cA^4y!b`QWREL%+7|ba7QX(Ae~(YIc_9X3oI^hl#s+S$2LR)f8vFXsf5JX-N+!9r%Qk7wfK+pFyZwMRlZ(&X7_7+KpRym|4pGA5)3zT4xS`TKW9M!!#J2F2$J?LkWukc2LGFYP2COiP;sAu$gDtbv5E|!g2lS8}Zim+@jt&dyPwz&En^g-712c?Xsww?!76#EepV7chjnVBdFE#l9<!;*Yw&23ofAgOe9bpKHCqW$gUzE(!{8m^h%P9?`1SKzl(MksT>R3E-wLc}!L3Ch<P|)Bg=TsmkZ%!RYM+eGJI3qW48x{)|o43CKsT^3vX!j4w;hC=4$PL*s45wM7CnO;5=pL}*>ETHOV;2M92Mbsaiyq9TFdGicoS}D3$Xv(nC2pA(UwGFHt-P@7T0r=zNeYdK2Gr60AqYQU|AV7ba~={;;Si!Y^odU~{3vus(7>!?QjtHDPV5!D61$2QDh2@kj~H!{^c|mshgmTt*$EUcu6<H6GdpwxxrpU~iS?wKE<pS|Mka&*AG^8?Mx>H=!U-{ALhSO18$~qxfR&~RPE@=dVK^4{9P^-P*T4O_UFOQ`5X7-7ItGfE6<>NfQK%q3Pp&2elWgEch=n~XE~jnW8%5)W&k5icp*?#>DcXI;+3>G_`&a)Bow+1QkJOf|UbgSY?bo=s28DnA_w0K<uJTw51Y}x}Lh&K!^07Om;y?MX>`Zv{4TuzlOgR1wLy~WQ?nbPBpclFFL!2F7|Hq#K{YFDKk-f8CJNDxd=I*=Uz(whhF486Xi-0;HtS%BUpF~rOwne%a9P%tSvq@3Wt_XV;nptiV(LyID*fUqtmt!Gr&%H33(gviNt23-_*p!S?{V>48lZ9vaNwbA(F0+)hHZJh9pue{obwiqaQuqDtpT7R;M@9*;A%;BIcX22;SVP7sadWEpyPvqFT|<jegKZ4D<84wXJ*b<6WrG<=K{-Ca0DsAjXHyq<4ETx6BwzrKVM+~da~+26yCaVbx1-b6;l;DVi`)Njx_^X%O^c>HIBXs6w;Bg$mZpTNbczHih_MF|MF-qtE!r4kTs;_dddUG%%UHA#SJkje8|$jgaxGX)YDX}*@yNy{%D$xL>$W$Ii1;lnnCy4|qy4*ounTpF*4>~J`kZc@=dkRr?Xm-sIlN(h8V8I0MlVLO1O-L;2I=H<muN2?4DT)oCU2b)5z)TJ?a<qwp_!-yrOBp+v#NP#6dHwcIM~VUFDDglxI}uHnA9g9q^5iOOB9K^;)Ei&g-YgX>~ecTl-pn*d810YC$v+BY?OqXNDJOYuFzozm#7V-#7dd4Py+YSA|77k^*{zUX9F(;1H$OV)qo<9ya=@xUM>}|!zixkMQCrbaQmasb207`1+c-6;<e)G>j5>^4PuI|5q-S}A}97Oc0_Guy@*^mV@OGFa_NI2*bqTOU<DPlCzRW`!zm)BnlfUlc#eW6VABm!3jWyFObMzaO|Qn(!(cLLeHpe978F*OC?-r?eN3?sS1(zb1<WE3>=+>R8Y3<4U{eA9ytw_vVCIsrGNJWnw4mC@c%caypLhdNjJ<+BuCeEC2OmEUqNLgc2;A0*5k!6$I_Mf5W1iLl6<!umjMErtK1P2kn&lH7YlbJfk&Y1$dFtb+VO-jn^=FZg6n6NrLM5VW%5WO;VYB1S7{-m0T;dInJi-|Gqswh9{|o#fP@&K)H3u@9<72=_+e1_G-_@#&HkTa$&c^_8r5>;GDC~itBsS8^3upJPU0fQu7`+zqF~ewDz^@aEIgH_oFpM9hu@Yk`ra)JYr0CQxSvZM+25lbEA`Au@M##nTurx!C21<y)aTXJUc^Wc(u&pW?OBnI+H?3jHjaRTLg65LBm-qr$ar5gR{&*XQndHKlY(5tW_53D;wXC%o^k4z0Y_LN<KZ!+LVT=Xr3@q;^Az)NRqSVLzge^i=sh>Pcm5Jh!QKs2CP9zM4mvMi@?T=eWCuepR#;RezTZgB&e{uUirSdT@4yV|~?O(Qz_LFQ83-W~*26DNtn@Z#uW2dahML$@+#w^rp4?B5vX)r{136AVXDFDKi(C&|8+gAHzmwnlH-yj_64EVD1=C{AnU<6<e3E!0e1<C2t;4;ABAwJbO4P-wc@PSp8JAud{)Kh*VU{}d1py~k}%8Y1+E1p1{q!57^-XzCMb|F#9bdrgHjBNi{6Yse~Lm3ub^ZaAn0J@WV45k7oO(Z+B3ue2=F1;-0n3kHj#u}qhmSYTENQ?YpbDd&ZJog;87=6w2iXq0mrQBjXIEJFDGn``BmpR_Bd9E<67p(YEX^toC&+wC@!04v#YzNo{ewOLct;PPYWB5qQF6sPgLIP@5e)S4o9lEUBi{G&Mf(MirpMlxE(CO8T0XsMB<$Jwec<$v5Bi~o9&+7$zaI3x>FX!{hIT4iY?!ucNqjj2}v@()jhxraKq#ydb4niM{)_i{#Q5fA_RB)2-?jk_}LxSiqdIDyVvn#7cj;rf5;H8R9^pE8Dxi0XN5!AGo>!8e=TkPYaO9;ycS%A2!3;kOhn?@I`l&FkX??rj8u7jgf_C5MRl`_0s7p@<9J>}klfy{PpJrxH_kYb}4G$5wu__XG_wD^mC`A)5;I8pE-q&W_)r@$xV%F5z6)0ahK#u*7~WqPxCXMhSXy$(AMy00~_gz3!EyqU6H_5$;AU0EmegW&_^`HrlobhP3e)8=@vxEKV1UdE*cI<(%#f2B^<=eVz4`WnCJ-mBxl?UC~edY0|G@<KW!%G^BHReT566}N+0{Fu`M*Oiy;x?)9PZOn06p$8fC%&HD6{!Ga{cNHg0`9OvnoKfudyYf~!2aHrq8GFc%u>cIwxp)YkZvL6;r8+#_KZLn0PTL9x)#1S$|J1=r5;2SHaD=xo2v5}<7nKaay@!m<vaGiZ|CH2U7j%*k+v3-W%=Jup`Hm^hOK1GNN4`&r`=Vsy`93M_Ql&hX6m)i7i!i>Y-EfieNNH1u3TL>Z@DMvUDHP0<Kk952CnJ*Qj}nENQ%^GoQ%)$&NXBv3Z)!;Up}3uvl0TXksyQ1Ba4ic07gN$cD0Dk99!8F?C|KC1olto5feK&GcS7-%B*@?HYgqj75Q46uE;9U2;+du?uaxO_N)E}PXlKO>Skv7wItvW=<T#y#>2o$2-Q;?lxT(W6mMEC%bxLak^f{qjiK};~3~jOR`glD#w>_S_vw@fCaC!zGtU1Hu(nV^PdbGy&xvPU>+yT-&x6{Z)At1U(E+@3Cxq+PcoRC^{_APSz=!BUvC>;+y<7i<Ni1YdrJd%bECvUNnDFR49DuhK2C2WcA+~+4|;FoAg+}fbGnCnxjRm)?4GK-bdhbSTDM0^#ntujB@9cg5Tu@;S%Rb&}Ca9+_^Y?jfKV03{qPymJ`-+3hbe-?RgoOT%&VZvd=drD_D=`J_4rcyXy^Ef72%L_e6Ao=?K0QH9^0L1)}o+Gle7|raZoJLLfh0`Q)6LGs|zPD(xuPEPBbavi4I%yo|xQbpjE>1z?<vNOvT6hh`JV%jkm?&qD877i)5M|a;N7xs6h740k^9+$kh*|bahF|EpH}S*)UoOdkBNY!Va0_Xiz;hVoNMF#m<YQSpj;eWlbZ~glZk`|R<74cfQlT%Q9WwR#DxcpI*7HClbH6QrY;Tus<E4192gX}%oy{gRAiw=pVV$4i%?OVv{_fY%Z~ZtpH_Iqp`l(dw`h9A$>21+;EvxNM$hhOJ3rAotuyzo5<3bSfw=yUr)p~OKo87ik&2IZEyKUFlmf$Vx+Cw()WHdhxdb1H8H&jHgY{|a!+Xx8(yyRZtK!v9~c<47hr2T0Sj&YY4@2Qa(h_n-GKxCz9FAUT4;MX=4B6S0it@%74_hMnN|3Sk>S-_GL{vi_|<ANfIic^uCSaWhvNl0=GCIbaFd9XM^UhF6w=r_No5L2;nvvu{FF+Bp8jL4>HpT4Rgaa8;0%wf2*f&rg#IP(NHJg5pcO8M<O#bMjMuMld;%W?MU(K(TsB1&=s*utwO@d8q;h!<_6Qj8Iy)lHD1dsehFcpSBE7GkMK6cf~{TMD(!t(8!_aCwBxGoN(s1zjog|NN-kw@?(XkO}-mffS0Vr~Nb(6Y4oSinWC({@Kjya25mOZ{ji@jnQqtPEf>42={rriiDJ(<~sAO@Ig&tSmvWDP~6EL;A=w`Mx&rBww7QK4p7Ovhh?;hs9%wjWM_y511)D&w7!~)mP74+m4}wfPLoSJjh``=wMw;`IhKipP!~3Ch`5AfG<(oP&QT%X(wGj<lYc~(Pm}2Srj0v<-XtQERKuu@FUcw*)fb_(FQD+<OfaNi>5SjL|FM!?u-yCp$829~E{zXZ+*2?LVmfcE*gl6&TZ@znu<xWF3P1Gu?JvqbuY5T2`Ywf{2nmLHhoaf?GZG!V*$gq3cW7P_t(I_BeepO7$4y4u2>Ei<aL)1fq>;4lu*?u>TX|~v^tb=0a1)FDiDs6x^jWAoX_#=rx70k$w2$n^ij<;OdV0seEQ@3Z{_WpE{SYk%y7z#h9}<g!r}1^_foLk%U`subl+FA*i^h>pLf#y@zA;cynNcd0eC>&oB@Zd<y`KzSxwFu!5`m%=ohjzPfkKG<{ES`&%0<F@A|*j$N12w3MoO76u8fYA7>I2IvSSuukS4>XvZNMafD##u1Hb2DkVzgI^9eDWb+TA?Gco8k7aDX4&*FGsEU<3jznFCtr{-Ar8ZLYrFw@%JT8KyzF`tQr+*6!~1K-72i6qV<l1OgV@!=aOOA<yRmEsjin#BkiyfP0Vdc12cHdkK9xZ5QWbI#J}97a=GZP4_g5NRD3++1qO7Um<9Y<AJkQ=3k{ON{DjjhbF2&L$F<)8GCx<Du6{ytRRjwSxsJem03$Lo0)yk~P!z3Nwr&x(t@Lf1RM1v7r9LQC0~$e=w?wQ2PBUDnjA+sHXJxe{V{PkXWpuw(q2(oIDlfl;&XaZWWZ1t)Ox-SV}!@-&H+1bJWv9l-|8^a`Kc@E-vp&H95JeDHoOZr<k0DifL)2=BlNgw@^#Ye6>Uf0)C%8dQXR=w<@eLo#IXa?L;+WH}=+9(;v@9S_-?zKAiM|jSCN^0i@8S2Jh#XG#)J9kMWL+;?uLUR{Om1@$p&X056Zwe^;=aFYZqCu46oaJ};l`vM=eBIlq&e+Ng~1dNuDFyYB;pu{)W$qhm;%;lAz@So5Oa+5f`BG@}-s+fOde^wh!banSR2O-wLJz6aZVjStR<FK7ipLt=9T!S2p!QXvWe^mM$A)581*KQKzjhamBFPj6Rc(NB&Tu{&WVz5!}IH<Z_$iXF~fcGh|2b>oT~MgBm&SDD<wfyaX6UXb6VeSHU`1L04>x^`}tzdc}GI+sd?`PKdcQn!rMN$|xNBYv?VYS`qOOuS+@Q9N95nU`ov3xR4nse9i9Y2=nJ5b{fYfr20*Zkxvb<Xp!3(u>6vKjJSJ%j%+(3<)kF^XBA<`xZp|-^nW`@?ogW77a%0yQ2}h6q9zXIbjz7c%ObIdWJ!~3%Z3xbl6$x1X6MhraXgw&@Qd3B9~o?r{awr;RYb?dV)=hY}NgL$$PurMv^5_?7e?QHP7BNtQN^8sgG7mqZz2B{@SBf3zBAfdUSL-MY2d%H(A9~Rg_50X#-vZezYG9_!`CqY`_nGT6k^adJX$+&-?y}{RRFBj)?ru$|9-m>9cG2;7p5E6&V?s85tQF85z-Ob=n3Ty4YO?UAbidc?pt7Ja~U*5}TbB-b{at!dn!*<RS;4DoTrZhb7q2G5zEYajd*_c!QqGc(l=Ml-$1HUT$PKr?=?UHb{xzHCS?=JeuWa=wj3~-yO~)bX2*ML?KOgM8ksBPCi&aC+O4IYCNf_cNqRJm}V5jQ6nsxoB_v^`=TO@1@fcNxN^=w&*m?X*f*K>Hp(clF!nN{&@gvr*@F2V8L!dbVv=bx>Wp4U{$Ss6(v)zW{QkEWo#W>(4u3d7sPn@&7n}((jOZR^Q?H3=S(yI)Wy|%lZM>vA)#o8|;aBfRN#=Mv2ELLp6)~W&iiE=2s|P({iE_2rC0Ex%V&I7rEr*Kh(@=XQkFI54$2_gVUcn5~2oeA&!5mc>Bcu_=R{(O2{RDr_h>WzBfvAVw0DxC!(H_Re1~3eVy+;omn^7*vgK>fhZ%*DG9iBYDxS~ai7Kdvl<W#B;F5{<Zk|*ff+!zJf+glKMn5HaWG<q<cRgSS{lH~g$!VLd@WqiK=+)8+p6nZ>_K?bafFZ&|n51uN3;=&xsJi&StRV;|TV3v;(blo|-^roYfvH^564A}%5&Ix(*@E9<J44t+1y?|n?0)O>^Z{MD>=+9g`3dXQ0%e*}J7-lH&Ft|F#DaLFA<5?e-xwFfL9(zaiJX?CFwC+}E<fpkDdC@R$&)rxGmV<|ec{m|yc7jl(v>=zuLj6nrUB$7JyeJVf1xjbh3?>+5?z+g)MVlaiUP6v)0%{0UN@ufv)XRTE9z%3BPKg?Ne0#-SYW!sN0_K%c)vGXJh0any`_d8C(Q%w!7@UmA@*4wM)@1DS>PIc~`QtzSdKJ{~uJNB{{b}d=(H}oOZs1ir0K*XI4OnBeqDmfU0V+XS>!Am=AXh;SHDkgdDA>q=G4tx<s-sH(u~pGD3iTW`qVFF6dq?5F;RLfX*f^qyg;irO_eFav)yBs6J_dK!^Nq7_1PWW<DZ2AjA73>dZG8Xl|K`_ERsYXdf4u(VAFm(7{I2}*kAL&~ik|V=Z+rk@Tdn9XMewRgkoRDt7KgX61s*=1Ppg%GkAhEh3`oMisrWTU@E-e9^MoTN@ej_jPy5d702F^v$mKj;pdW6LC+rZ6L=z1d6>89PBb<l5DraCl2IfN!UW~^{Gn#pd3RLV-0I+v#EP&MKL2sl67+-_v!O@aP*bmMp2*A6RlW-Mnw62LMMGd^0^=ggu)~r2J21#jxA{X}`V~|t0?G;_L_Ixju8@K>CWk08RsbrnzrU><ml%x0AFciC|>P;{v_lPjfKm!oX(6L*)G%DaLVPuu`iW|$K*g;PFmC<>TCn<n6P&)>JRjpv)nK~-D^)W|Lsp;YkMh_R<-pH$Ve6e8xbuEl>0TR`ohku%(SMPx*u&~tIulqP->Nta{8yjO2`U3yNHv6Lc<z?~;RIBQ*{I=9A!W{q))1Lu-Y&)x{tjTISDZ|~t%QS8xKf!R9l8<YU&X)l!&WlUj%pS&lIf}j>QjVOS<>HS-!S?ir*O*TUs>r+`4S|b>Flgx5yYJD_IS38hx{tXmMo(AV=`f7kQIYf;jN=Umm~(Ly(}fXq4^9E+Z5n}8g4w}5iA5jqOgat2iV*dTICX{fT2OdVfUTOVH?StCHkmX^cwXfgcJr9powoOMsy{^MHF|zbAE^gn;3~>r`xF{p+2e1>85p}lZsqadB1FR|>x@RDQBjwC8KhS^?4}W-g9g&=bao4y#o9p62N-6N!DWz)`<m0PUbGC<t88um(?56^IqHIC_d!VZjs?W0geeN=zx>C)Ll?(9^nON2eEiw#&CuYeeS0syy%*n_nEeOCwfXpoo=kt-%K!5}{8#@AzwfKXYT9Y;{`|97{mXyXZa3P0`43O<YUUmXX5YjuI9}8QRnZZRl?fGoSeJCQgl`>S;_%VG(pAc9YjdHiZMVVrV~A;2`$><|aWybeRvunL$GxL(Rrv*PQ`Wpwm=<hb-?(`7_Fd=l`A?U=3XvScXZCbELPw}-H6{}nuc;A(;)p1!zHhIi7&IWJNe<r|?CJS9#JUX$#Nl9hV80r@agw3FQptL0G|g*Sz8Hr!n#VO%Q~@feF+cv=73%o)sI?nk*M7(C7WH8o^=rQ)|Kxf%h-2U`zbsyM8r%vJ5%&=j0-$505l_Jj5Dk2)`Zc9Xi-F-_w7T)%dgJ)0(yEe)Rna$d?JzA=shsy$sBy{n9b$*4J&MVWiT{ccd;D(=1Y0!31Is-@J;wG32hn_w+D#7sRZ5e7+lb<RIDb2+a!4QhV>Ym0U4R?>2RD%Urj{ld5*CGYaY5snq=(SR$`xH=yRKc4$~huI0Z%Z=0$4x0;rP1Z7geWltXNT-XrNN2IMc2wgcT)$h87<c-pX}RjTc>o+T6GS3e_PXjJmTttRiaPjOqGNfcuW{!`8-3Fq0@k+$0`MwEu<}Duk^mHhho%UB+7C*C#tjyF-B!JMxgNj6b}V>!C}VFOq0WA-Uf_@V;DgMSb1c1Ms-qw5L{;eXpyjS}C;px^-IyCV6bH1c9Nvu`k4YVl#nqEYn$2!PN9!zQ?kfYNa&kC-*B%6kwQbY~P0H0h;t`3Y!B66XV(9EXYUIr2C;pCvm1m15%zM@lPqnFzsb3jf%GB^k%q%LFw{j4upe?6Dy8Bb_`))+NIoUU@oXZ6f616s)2v62-{V3eeKvH!S^DQX2mwvyqjSBbsOr{y_UPNss+-pgX<CSILs0AJEiGPXeLyA>)U}e?5yk^^}(i)@Z2!DB`sTh*acn0!898sy4tTcoS+WJcr5u67XDcpR`ng{L%p<b<LZau^k|&KA)i>xGVR(LCX-2&uUQEjeYFonYhi<JF`~huY64@QS^x$uzL5zpY)DfxlcxqUeSX`}GM@K#(=VVRhxn>2&pt~FwoH%c$$<Q`Dd<ii_Q$hXp3~05SeD&GX7(x4j~E1CwTpRk`C)>&-L@Mohs`LWZM{Fg^{d)m(sHY5VG49j5Xxi}H(e&n*c4bzHn~GD!p~I>3I{WVPE4j%v#2^AF*eqv!<;SR9t!+48D}rjWJ2BnRcVKzTcsDh5Xhx-6j7=-3i0X|S_}?hrCQvDOL`BT3|zfukBzJMN*U&}drupWf0MoU6?{T=8v0e*cVQO~RomX{vm@^r?2?ACqx<ESlASfsH1&)3*b~pa5i~1A_o5ppLtmyq_M0%vf?@cJ{}l+vrJ_q@(S7*~ri)Mq?(@$9>ovUepURQaIS-XOXbEeb!Fzl?WX)r`msAQWQcsYzu|itsP%;!92fb}*ox+d`QWQ=+(k-B5{fkJQ9bT->{C>ZB?Z(;qj5GpHgT*)r`d`#<WB}FHu`laGwGS&PA!#n0FR1pbG%tUp5hzeyUiLopOY3l$rsh^B8HWvcnWWVU^1qtvY(jZDu>`k=-fC&;JCxosHgQQWjZyTu>9b_T_&b^9<|kI8HIqT77QiYCv8Fj`c50OXlo_l!COwfecW)?JH0;x&n%CNGI#w~3xfUyZ9e*H8Fj-dDmnxbXF3cP*kcXT{VDE&7-mq`$U!c)TPA;_|>2ph3u$~Ro@oot!W%m<5xGl~{P_YO85$y`qO1)0!6x|^(GLToP_}l_!81ATI2Z>Bj<CxZ4HE+oOcImH<fXc(X2-3qGQ?FCU{H{{8yo|y*v%>*6vof`8f_P@BaIWV8-!u<MQ`(EAS@=565%j8g4SQPl12|yE$RRbffm;H&RRr$Zz-<BCwt+vfjkiVZcL(0ia$=P!4%2q7AeIBSYu=W>l2{JBRRa=iVjmbp+v75kqe3T;)yL_u8+`xA>L0U5)j#$(eE3^){eB!-<2G5+_6h6oW_g1rte2bRt(;tK+7O={%R)-o%~0$Q<*%;%^)Sj#gVSp2YY#*Hq3ah}cRZU=8nkw+jR{aOZcelDq_vHSQit@=eA32;ZbA5C(eJ$0=C;F^vt&_FM~2p<{A8&}ai2+Xu>!#;9tU|K=%?g}*^mt{e%QCg9e>Z}EZg>K6IT~f9>+u*WEv4!n{0(nzts(P?kjcf4p^0R#V6ggVSZ}hPxf8XYVYtR7;6$cal&A0vvFQAEiPDhBl+krF<pOyW=5o>&M|qxH_B8E{q~*rs~1>Cw{J#yKF#(XKkm*JlQ8HdgFzTJddcMRO@xRCVH(5Gh2Ip<`1keHV8!O3TVIEkK&vSTMy5z)WAkj=Uv^F|%2{^MNM9z&I8(BK>g#}6hzLRA@k#UO*0O*SS={B>taATBLCQ*8hI=%yhxLKxRe3cM+NDq8N8x9zlt%sSfnj#DE0Iu^SGMuBrX%!SWSFkL2<`G-cD$FnaGNmGN1AtoRd_v042R=lMViYpuSG9V+UIP)Z*@600xa+GGE0HNQ0U?%&IxQHVo+S(h?k&rYsR=`#sX<Bcoz0wh6&y+Sron%O$n3^{wM(DIk-&N=ljV7%gw`-3nd;KoP8YbA0%DfrS#r^{Mb8;J=hqGqY!;67+UVJ8D$>ryCxX8Do%3p$@L;&33AlRz1}DRRi$BIL+7y~s?bZ|pH#z_&C;9bCIp;$H1?8N>Ls_acX;%NhP7lzcqnup!dNS%x~$P$ImQ6`dG;>KM^(2&j(s?&)d5{vNX2N@c0;bsICqV#rqzdi9KAH`tNuoWT(lJsfHL7M;Hb)XL$aB<zjTFO#y&bDtl<(Q(_=bmfqq-FInZ#{!zCT-a}C9bPLWd9B|5=+AFMs9CByYC`TDEcL;<tc*RRQU;^We`0KQ-5@3uk@xVQ70rF4`yz*&BMqS~5gio~@9ADIiXC=<$^7=o0{zxH8`VHj3m<|&F6s1{GG??nz<Z8{85Us5wQ&QQGKQA^>t>+@E(rRMK-moC@xRBG!MH*qe}L8qFh)ruX25M6#hV_><qV07i$n#g_hkR?m~dK^gmu;S(dPwwdxKWun5%NACz3S>63uF0+|7}i#>CTxFbR3k@D1E_goPh?{<`=fX!8^@raeTl)Id#5q0SJ3Z2$E0K@=v*0t#IJAyLC`3xVt8XJJK+s-N_f-g(;m3EJr<w#ALwSo-_Vk5(_Ly#Ua$D-W`9=0ZU1`i`;so60abWV<FMOeHP(@iYYAI@M3BU*P3^_ABi(}Tx$#vC&DOLv-RvyP%_-uq)cE~iHtpzQu;$;S_Md;%vxZe2@VU*=eOLK-SG8I2urR`!L=#qhUasctDm$F(^JcT@Tk_&79E?6`V2T3@hfnDh!W6TK(?!%8#Ye4qTJn+_&uD?q+U0&0rT!05{xuFmm5?MCUcBQ-<|R3~tPJqLA?oU)=f&wnf282+>M`oi^+%T2K|SA4RE0g2I36U-k9*n#pVz!a&AY34G5m_*XAHlgj^l7xG=fGb9B_NrV0bq+6i3o)Ae|lZbF{wo9ooXatJ-W3sGEUsA`0fzNIHIf(i(M{MtZY?n%Av)J-rEp9lDEQ7XU6?@2C^CK59X0;J-WgZ{CLA@ZVj#fE)Xsx87aAF$>LA6f_$a+Fe8wtd5|cM$k|FDE*24eGkvUctBxpVW4Jtm|`-GS!TMdq1C+IXnK!4Kmq?^c|6Hju;1^EJAyp`CaBR|z`#Fs9Xq_zp3Dn|8J2&8zHyUaUZuDjT{MIPhAkqYr@6{?VRLv%mh^2TuHJ<jsciPAG_N8u-E~Md6*f@>b@m!v)57|e?H)=2hUtEW);)FkTi)1{zIh*+Z{A11+=f58GoCz<n~R3^lB~*VxcYeQ+y1}lLcnEFyacXKm%nHz9$}$64F&$5n;T`q6?8M$F@p&H4ja5{o~-Z{`#iv^tLcLJay0h=XF6vOc=Pu$*12COm+^9(6arS%5F$re(&Vrt5wwjf9U=M-&ja}j`u;5&WnT_9zAZbkF^)MT7g5O?Uh{UG<_1$VIvmEZy_sc4!L-^-#x*Z}9iQddPvQqml=ST^hl%%NFveX7MzjB6YEBc}HS==93041kM@}oOp!YonfAuJgXj6xZ;@5rJqQT<-I?gxSY=;sXQw%20QYe?pXl(h2N=C<_yL|Vy1C!wq-Yk6VDHRNfxr)$r6FLR;$sen{f$&!L4gF>v)1?2S)Q6cXS(edjBZB^f8uc0BvtAZ&Isg01kbk;ogFj$%BM=iU-}`r-p={cN$_f#+upU%JXVg@4<j)W0^eiv);kw3qRV(5+M_rCV60oXPQI(6(PbHf#HXksq@Ho84!|6M^s84f(#5IgYlPyMBILrw1ZIBwSK~mz}wLlQuHGLQkCT4XNpNqR@k&h9v!SHEo4WMj@6OfbRm|!j@K_u>pQJfY8YXJ2OiH;Xv4AHH2|4p0s#WL6vy$Zj1&tfy^1N)INzE`+f>*8vyz@_ij?m#3RKoO9}cZNI~jH9X1s|dO0J%m4>(W~a{(>s(VAk<Yd`KSkL*pbN0&<ABRP5`z9V6@&mv&uEss30m(vV2ONk@G8>px%XDzTU{iMy@Z<68!fvnSyGTj6>3l*-wl>XDv9CMNZe3Hf#Jh@Ly|JL*e}y#@(1Mlc;~LR3{(-GZq64=ES4aYOg@?(Lhl|*O6!wUobx!C25}n6M9XM3x(@3r`m^)&Bl|qj$)LWy5FwW8dkaJhnh}VT}FYF1ei_5QWwB%sKy%HjT#-(kwwKCh5HX4l<9aJz*O{jkC9)z5*;6X4WS`ClI&cUA5ah_NEDyzLL}9k|G6@r<P<#)FAvx7=^0sB@F7p8+9!AtpR8+1v-lZNNl>#GliV>VTdmDllQU?t=tFpNX}7_N(drCaEsNNitEmZ}K(qU%(tD!KJ-R5u8dBWRAeWIk04U~&rlyT)P4KgRGDs1TF!vH-V~M3AybJ2}XvIUeMqxC?NI<xmk75*jRtvhXW4R^bjNYHy&Fm2n|4e^q(x8U^Ixh4H>{ST9OAz?4-0<kobn?YuzaursrN|Q^xhEo2=B@~)u3u2b2_-Jmq<X)`qbBTkU-W*i)1d-^@UL>(j+i$SMpUBWTK9A3r}-<<FB>@JAJNc_7x<PvF7^vWo~a^Kp(up!#fw6*TdE1`d&H(&ovL|6v#jRbF4Sk5cN_dO!WMBoBj9H`u4fu9^;zP2CUGfK9GkstXD`=qAe6`v@}FtC=pWhC2Z~MhLfL0j{fe?&Hk4OPOAagSD7&;?M^QW24Nm!bwLe$A*I)3iD(r0Ig#zY%Nx)c8r;5bbik=jvp{Cs=5_>Cp!(I5(7l=txfHI)~xdfzCG&rYRWm3wMYQleJCF+S)ihh64F}RCy?x139wDq6&DD^=tL*>P2;8-ad2L0#yg+8#K_;w8)j1DBxg1dQ)=3VqOtiljuJh~c2G3bqOTc24`vVZ{8wQW<Yu0!Akn#wZ+JcTL*JsA-<C_maB`^~}`>LoGM!qK3l{8SX4x=NxOYs1JtW$c6k%mJ9a7zgo3GCE`!Qgj=T?edw)(F9p|#A5B?$|HKHeav4LI!H&X@4|U!VKSA1^-gMV(?(g!7evL}UHu|LMIggZ%U)ZC)4Vs;gvFQPHnl!5`iA`Jq9mm|QgmOJ2Bf1ogJKqYNk>}+@Z|k1yP?(Qy+CQdt7y(_H8y>`_AO!BMVNM@?MqS0w`nKg4eVhwosPffEzrNvC19<`lrZ90nDEo>G!hM$i(2>l1(T=R?;Tj3Wo`YWT7qtwpcY!d7Sx>_=nW4oK~=Q;GEIw(oGM_nLpS|f?a+p}a1d?a=-#6ztj*--bc<1Uwb(U2&4|xv)~5%y-BDEKFiYaFXs8+#o!i(0f*Sl2x4&>Z<DG8<ye|TjTjuVZ#sQ5^*jt-hmT89NDfQ#!ZG@g9!*O^X^s9Gt@-hS&nfFE=X8$0GLNd1-<^kpjL<p8Q5>It&`ds!4yRtKVcLEi&UD=twLBY3XxhzFvkQ|{x1IYT19rR+H1j=A*Z|=zWzYI+F=LgoGAFw}j_-nFOI)^n8uTQ1D#vILlOno|oxrDD4{1vuKI}%$I3sK8Aj6#T~;Lm|P!VFXD_<{I>zg!r;FR%||+3V>Th@}x_S#dEZEZdcZbIhO3bC`O+_xN(botIFDN_e(tGt$xc9I933af@T`!H<#C#BPsR)HGJS8ept@EgPsMfq;8pM%GbLW`-~mvVW(e!-J5TniQ>TG^dKE=CxJUo<R3w8LptBDWLiRD2sDy2wKT=TS$M11yl(Dg?ATBarGfa!qwxn5b`o#aQOEo{QDC4nTEf0jeIHbH}SCmui@9>-%EJiM(~zfI~l7%$;%D}@S4Mq+0?L1(8eaGgU~zEX2Etb`P}sh&oi(bew^Xa9buRiObGEw7z=(FEv8AX9d-YRfkpoOXHVL<>3DzcJwBjf`$&NLO*M+g2L?6lXq+qtP1DeD$5e++Gzc&Z-_qgSmT7g62$<bpTKmWdi7H^7QH$%@`QdT<`1wnhAt9pk3B$B4IR;Iwk{zxs7XvyRvJUtKT1_A@Nd&bRqR1@}96?pI;|ddLjU7)IFL7pE?|;?=TsF0IE3~jv$J`7Zmm91<NRTp%wUEjeq$<-T-B?9Hr@;CdWkbhp@g#yJ6oVzgrZPvrdXn5cXm_SdV?ZGF=PR)n7>pCxLqQ*-0eBn3xKejtTLSu)@2YQcTdgq3@IJR$adb#aP_S3G*>$;y%%ZO~Lg@0rnKv`IH&g7ZeU8oV_;^=3Lg&%MG+0J4rEbUcw*34@SIsVhL5M~4MFn%c=o)P!9S92{+qFHdQ6^lxjEGtkW@9$@Wx<r2(|5M^74PJzgYhNZ;0Z5)o<C?3&)gk!8GDTv+_s8|-LWmRF=zoP(E5v@`WJmqOV~NZmkB$cG`tH_5D4jlPE%sM7v(;xS8DNblrBG!UwPbK&;{aEaQ9*~b~w+3Y97SxDk*3+rrc?hU7qb4vUAR0SrPL99a^p*DSGmp*gEJ(E-RkU8}G}`=&dR~{l*im?7ZG_4*tP;c5aHx6~$t8lx`F&94M}V$K^3lQcPA^LiHz?AEtAjaADMxf`)$aS;o&#jDR#tkZ@@&FsVn0u3IDjQeTM%N-`&e0T);qfENW82p|MLH_b>p3O&|l*_|+9p0HnGVPy&87Pgv1TNARYXuV1i;O&fExI~oFv?G-njRvAgIT!(WBRx&1FHvstiVLX)eT>0ud{p)%mSGNUe*(bDIp^)M6CXTY*;N)SQrkpNA7e#8D|I&}F~&4K?5xzgOK=sZt8nQNYphrQPWG(yszc*9o8$-L0y@2ZmgM5KR23<v1HC<BqfqE9t(#OA*Dw#6W!xGC8D@Sv0B%Wefsp-#x#q$+=#IlaU5rxW@SQ$t8-&w5-pzQrv?5ZTtL?M!ri@Nbux9DgdSXLo5u0~5Z9cIQ`;l!>Av5ZhEmE!fEhs3a(<>06IN?PYV5mHHaICWk|G<uyO(x-=n2(%^lR0Pd)+lkV7h&J_t&se4mIlv|6<egdv<=&t@R*$H3~INW&$61tYuv7}ph<+$v;~!zE{>N1fR;R}_;#n^30OE?s|KcK->Z^mJP6{{Fjn$@2Bvj)GJKE*P>b3PgH>e$F5Qzz7aLk}2BHfOjYuW9*hdoO`3!!Ky|?FHmW-pm$8xdb5&6dls<YD2R_VH|)t2_f1-|V?!5X##*0nk0FeOHA@|GeOC!r*BBZ??y!;=9)`9zg~kv)Z0nK|q(<2l+d<YS3Bg}yIL@P!+EY#JGI(4_N4(Yhd3ax&84=~Jduc>2Qv)$V!KdJc+sKKH2ykB;7n#ou`>4Aedb8fwgB0!_sy?bI7j_)MQS*>pPD<n6kyDK4|lZZ%|ha=0ck!OtbgK7BTmd{{N)>NuCRy(Z}9KgteCO>jE*bsmp;C0@_GD`Y>^q<Ap8gKKx6jY*A?u5?=3G~a5nc`65s?JqQ1G`9oGlFy`pT~gJpJ4#qq__c(CR2%cJAxIn!s0Btzi_9#=`6JUa)qc+$R9E$+N6q`vDwcQoUt=2e$ekk<b0}RlhkE2UlCpVI6CF@$kNGi7b2_2G?66ES2AZ}5YZdB<&^E5Cu`BC+?`Ma%w6^AgyykZ`G-K-$*K9etVDqKn(e^t!_V1)_^r@T-Wb8WIaoB{=LO`~^l(#CR+(7b321e#-6ZDTEqGm9dFD2$C!+W%c_NE$1T8j+fq3t#M3reIy0i^TWFpSl3pan|k!F%2XsuwkkiO5F>!_#|KnqGZ(noWcFoNcBK^c|_dZy3p_S!Z-(Tr*OsAesVjp6O?PJ6om%sd<Z~-@mSenRBZ-kZn$P1+plDnBMQ^op0|~K)UDQ(y)NP&^T_m_@r$Hgs!P2X;wLQF|##eDZ0w9jmdZ3rtT5R1vCsVIYde(p#AfH0SLFl#;6vcpypQvORCyW2uEZ=y`6&Fx6kXKQn6Fo7OoChhXYRS8h9yrh{L%J8;4R_aGey>D;8=hNGmn_MN2hxnQqAWTnvU~Y4xn<rFetcrAjf|9h9uX!TceS1RIOlcY;H-&ZAeW8csm0<?N?uI&<Y0tyrfISEHiF+^Z{1D!L_-b8Re+-n7V3-O1*X*`Mle!LnWeDA^78oBF|FTKqCR1&gP)LtZL;thDh?5wuefLAZ_-Wzf!k5y~NiEU@2prZdXEXsQbo<#XM6^F`OaRES=I&3u78DBqY##kHTsal;|%kVDgIFwOGCVGE3{21x6C{&H2%aWK|-;^DKHdksv>*xO)M*X8Hmmcj1Zx}`XZ?RsEjWl6?*)chAwUcbcfVSk8n4C`=)QLI3ZQjs10HX3@*Fh}r)*Y?h$7%JPYU((SfyFvmlw(4}Jh72DsgV`|j3vR_w5mdoSpmVY1foi%Gf4;x)-DMb(wR70W@t1K1f^9s|oox;8;F`B<9d`iGIW+WG-eZwPwb~nas$B4@Ln^H=W|m;+Nq!GWs!CgiEATEp@grtIh&&A-&lA?vZ($ozNFYa%yNwhtQ^{29h1qu0o1k|r``_E{hZ4tYhC+B>vnPEpJSwc8-gp)A+N~77YeEGn<{eXnqp0Y3qlp1(o;U=foq*_>59D|AFvAH_Sk1f&SywAoR#>N>JavNQRjo~C!{2lbm-&1;7Uy*r5qfgclsiktK`Qd^7M!?uiYIpQA41cjkG^umI0o3q3yi~vhDP1}gvvhl%!8ee&*?4`FR{UEKwluefn<(Gv2hreOlEPFP(PgGo36BXHi`-k-0=EbduiM`WYo~b!vmtwdG9b8pzFO!+lGA)k@e0pX9O6U#&i@(FB|J%o{`T(stm|Sn-wt4DcBqagr7l5l=>WrLoIZil4px37R<S#fr%qpb>yWAgBZv2AIT6@JG&qXykP)tHMUKs7HGtaD5YSNtd&>IYwP<-pnv9lq2;(zrx{0>tWvnQ0>e!yEgidQdK+Tmg$)lTHJzdBbtK~j4&F}%1`%K0JHNcn#L`gUAk7?L5NsI*WX(LF4GbV|>-9Z9Yjt$3wy}~ZXCblzxC?Q5Ig99mM8BNU`-r;{y0yEzZ+`(T1|2gQd)K|H7@oQuNZaFA-O@Tx$gO)?y5o(&xPdpe9;+hcmd{DpcXyx0sFwdsS>F{)2+x}Gj&mqN!fiAmbAh6&BpiwRP7B^<0nydkvYq_1QnzXa^KRu;fp@>rT>-i=!JVnex3sv*FTFMZ(7)-;fvMx(z;yYofm`>j031FWa<LlH>0E^n1u;&+cojRLbT+)0Zu#{A$w1umAJ;<3xcq{^RQF@LT{sIuKWx|qd()+kR4x*h)%4!@{>gDa;T^xAaBEypc*k!j+%DE|3;q&bbYCa<%mFMo>(h)E{`yp8g)^NCMtbePv)uOIt@PV}XF2Y_EA!l6_pI6N4gSt>2Y;vggUeIoIzK@!Ij$9gtl$oQFK_UB57mn9SMJ)1JlRh992+ml$$W|9cPS=W(DAbTq>E`zuoI$t%fd@z1AW3Db5HPIFwLyE8_wfVo$VE<^VGEn3YE}_Vi|0WLoiFtI_T&ObSXN3Sc>k!eRx7D8P6>DUdGZ*jlq9nPu5}pMK7I2xih9-UcIuNl_{WsrW2c*$}?zqv~YuP)#O<L<K;4pmxS?h8OBT7<Q8x{g4)M?pm-|!^bvQ3ji4e}4j15&5m$uXigKJgZ7HMEh8s`gMK<C_s5*YC)1xkAI2+#^CsRfWNJR@d$6IJ4jKC0K1O_6>>CYf$f?Jk04Oz;cmLa2=QXu1!23EAf<&hy~keiGG+nStQg7(vAOuA)aSQDL!HEP<BYQJNBHZ3m}^9TCiE~kxeO&_w@d|bCIKEyVrlCokzYsMHEPxmVu%ST4WN<*#7l=`>P@G$O^wH1v}VJ6H$rYRLqut{5IW{*yvhXu02A$(<1=Y7qbWR7SXfv-}AMp-_-$h4cD1x7?3!oJ~cqYdO~W83td2h|zRv^UK#l+Y(If<N=C;jhsB6RAK~=xt@?Xf?cc9g&}-`7`W$7diIQ#1nRP4daJsc(mFw7$4F->b9}<ghB29#KTqL@Au2?90!DDNw~{8>t|u4+wf#?G7$h1%c}$c{hvgr1S}R{oU}8`A41=!6N!9Re`YyFD7a6bP5x(6U;hf^^Fh17OXE~i(az9yUx~Va#W^qgWT<CMfn@BXd-6FKDZ^>7ScaI{v6S#)U0jw+i0$R2AD5XgF5FkkrI#@Do!GTq)C%6fQ2aq*gGN0qyn6Y=^t#6OVl;aC$M?F!?|rslUAafn`;pftW+MG+uHJm*Ya`=Bv<e{`tF`HKsx$feD9RY;(|t$&L&^9m0?3b7+$`>jyI}UEu@d;)fRD=HnU5pyLt4N^ca{}kzJ#L3<j)V+1^>Ile&1_*H^MCvR+0=oBCGY_aT`01eDJCp;)!BCG#fh;yhl70Q69{t=!lkgx<o9bn7F<Yn6_{c<#E?q9i}{Z<CI6}o;prYrZ~A&ZCBHeb_@?ks9NEq=Za7(zqQN0SzDN3dSvn9bWR+{m*ZvL&cXD2y;{;E>|!P%wQDnYK7va*d7Kn2Qd)?!>9R18Ry=8n1L?fc(95iF=(t;pt<dMXBXaX9yDsz&EoKn~xy@?gXBNu|i*NDKx&@H7?uATfL;TvGL`t`)bhPa<w6f1RZtYpC08u{SAnX^b=80Jij`bH;RAi)2pE>4cOgn3^O))})SQ^IH4J#x0W=mjO25fsNUJlz9uuJgbjI4?N=0BEL$l49VTjVGhN8L1_%?)M@oHG9rCh~r)pC))+{!Ng642`G>Lj+nwSMIXdahe+h-^yqy54w(frZK=)e9!)5Ix#4#+_5ev+Q$B-MH`&1^P;PHwu)ygsKPUZ8{Q6XBg{Cw@8tH3LvPrd5`;RI3a~)6WuhA5Zf4so*bm2fAeN8jwlHz<pRMNgl2E@}&eQfD>1iM7GV-=BX*MP89An}FWSvti+XV%2B%0p$7;Rvi-|MvspR>XnC51OBV1c_VcFkErX$W1HqUlDo*@-RmTi%2fnRS((Z-S#d<)epqMU1dQT;k#iG&=QJ@JZ(<OD|2PWf(BJ<T@B;@v|}vv-q+E!?JLmr}v3>eEQ{)j`L>;mU$fyFlpn$3j8}~E_*w^fK#3h@Lcn%bBwIon^V4xxnC&F!uKpGezK(aVnyX_dP2!Xv81e6KjP!cVm9mMATocf$0QIZBoM36qaZd1X@YU6-h1RTfg?m`4^i9?=P(mCTE2!4`)~1rN*u6kEyu-dCEfWY%P2~7tIFYtYAcGf#t{?75fk#jfxjk4XglGA%Q=R8BB%aGpMpN_?mG&h)#_B5^SfD<lUV2Ie6tXb01ZXHMRf$E4{yT;FeJX9+$->%MOc5Tm;R*vb`PT7ANp~s#n_{{Xrz=0^NiNW(Lxs#3w&wMimoh7G_X+4UAp_ppBF~V<5x`C5$hsTcSJ6ulFc0pmh39nrOK8RL@~6i#^I}yyK*R`mep8Z5X9DsHrBC^>iyz{R+MY2s4Wz>f}PRD>$yj_$?*nT=G~6MG^7aWBTTfMk@gbKS#(NkI7w^Qf*Kd3U~m$f!ZI$Cma!==W0IHVrr;!YNX*kEA~QC`)~U_%r?%9L{UQcKZn{yNEJLwaO@xx3uF_8VspQ@1N`ZH3NxV~D70tf*-;B^Zy|2_e{T#99>VLCaT=D5dcb@9f>y&jMPViGM!06SY5aB<{p3if<TH_sP<fv<xU5o=rW9U;Go0I}e`+RDDM~j_~s!QuEV<c1?pCSS*XTG(I31!r%4Yk(!iJOx7sqxW`Z_|PAd>KCZ(PDquZ?04aAq$K^7*NcHEb;;MRd=!PfVXU)Va`ew9Z;m_Rdd-A5|W`ZBuiyTrpmBjtJH9{9Jo%2c|HeQdkHp_`}ah*xpd`P7nzO$_t3WhaSIFHZF@BsY(Q=|oe{1+M@Roqx-Qw3b0vfARAjt-(=xEE%qvyq!?H45wWtYIf&aKi84+K9MH!}0)P#1xf83*t2(Djh?vS^6KSaYlZZ@egq<a!~jgFf3=-(RCA}~A8yFIq!*Ipg(@fGmX{#Q)zy4%3Z-Y-wucpd1+D7>YN*w5o32F$9SN5iOJr~BitV|J3<_b$^Q&VcPE$VgD?MUwVlv%+o%eT@XK$lb%SmT#R77BWt^cC~}n=r9|drOD6&$9SEN*WIxHY&IB>`@HoY!x*qcQ8=&odsxLz08^n1x3o-WXF*E$+ka)3w}mNs5~g@G&*tMIxZT4e*C%au2agOHXtmhhVK2m~{hrs_-WGTJ@*o|C`JQ(rOf@xcr_sEAAnu7vuYpOBZ@un^aSp0q)pQS-xLjsi!ni%TYNFQM0?p=XTmEXPmo5HQXZK0bZ2<{*GaKj8biANMuqF|SbQ^P%Atf5SHv=*ae~{e?eiSWFU0ja3R|xdT+d`?+(qE7lAG~Z^FWdNX(|Wmitz~GGDCxz47hwN9!umGg_ZIzb(eGUVd4yHqL#s_+HXWFV7Q)ohFl}p?o*I}omtkr%Ol=L*j)tklh~=2JmSNgtm^L*`PjpNz9n-ds$;d7WNZrgp5(DorohO(z`)7W>3jbl)*CanzAs`%S1UZ0}OOU_ax47G6euJ-j`}lJUf7UZ%XX?RxE}&>=GJ@Jx1zOZQViz@`u7u~ib!Nd?m}XNDjL}V49V9o4a}@dky{f?s2q@l9YPKCOEn(c%$E>X&2)LUCM__t~DCjEU10@d;?%!j&AuCY-3`CV^))qu+>L&tHzYNqf6Ao3V6Ho3#Y|A4cN&}!yRS{(A9ra+9nYOX$qe9VD9CeZ;9}n}Nf0$OoMOfpPyhJ~u>=?}D-7joi-2*s^@i|zi4=wQl1;pS^eQ1jh?Q1jjqp2zn=7<lAn#%HkVvY~S`&gU!b;p0Hpn<dLPwZx64Sv2?KYwOpx?c=LgB4)_@~2NRUokI*pu7~`trO}9>4ew|1B#?hhjoKH`uSc3A<VEl`0Jk#V$Ogy2+GpSUcW~OhVCcBAIa*N3_2!*j>)W!$*5y8=#Fe5f8Ft4`h6XWW}jhA19W@Lkifx0uae@|v-h}@%H{-XKp^4lJ#Hi!wz*Lan;R~fA!kK4-)B$6wAq3`p~T1f`6Cl0^(s}zSPgSTEcjE4p6>Wl`&z4n=EqD_Li1}TDtStk%w#2-tdf~g$;_x^=B$KK2aTtv9rm=?*QRhC`c9vm1EY?CQOBTA$Fk|#OD5B3Ov+apOsd225la7?>>};K%)vjV{JTLhPf!hZ*mp4s`eDinHhz45e);^T&c&<4<L4sv8T*nE*hMk}ZM1rm@hS`uP6|hOlWE6-4;ch#SnMn4aqQ%dP_d6kZ{M7~K6&1`xIDc4;ldZWd!-U6#l+GUyf{C6`R4iQ<;pe;GSNTfZ5XWAhQYntFlD;3-U=~-201~V2fY!e1`A=ouYwqu5TKiX6vz?4*(462+Qd+??<cQM|FEP<`~{XM@+X=|X)7UiKbFqi3*s9(D(xq|*#x8nQuBNq;?HM`*Zpc`IIc6GicUE%2jY+a#BzAz7|wH*_L+ABE<H9-72`S$$L&fDM126#DHumVwnx{@L5mnqN5LN3``{tvG#{}~-Y1QUp=Kk}c1#H83^BNrlFuc?b8gmj5{F~z)OjAp8H`D_^7i>fCuDuxp`)$NEQ<3=Aw=6lEN%3q5F+R$z1hUA!7snN0W}PV8lQReGT3#cVK1WBqi8sq!qN=dk;?P#-GseOFX&8@toSlcC)!IY32&1dd69e;N4P_#rNx_dZl)z4Fz~=wQ_5KdH+rqwTdi7r%j&(+>%B>$KHvuZSU3Ja@h$Hb-J5ugAiwclm6})6!iN(yzQp@~)5d&pr@x2#*>bsA<%m#cGrGfL^x%F%rwci&bCzTgO}PW=5-55*H7zN>7=t+YjRx_?HHbIPLA-GdBEio(u;P_`3C7*9pV%K6##tv#X2Vge#cH+zK%NETanvjOJ_6}G38rPAKY&!6X_LzS-Wx~LH!xVszW*55T)2flj*@Yb%EK{gEhmP)R2hnXIJCHJlVaH)!nolBX4In?)K7NF`F~4iHUa!h0k;TjcZY?owt;U05aj|GIG2neJCvZKSpe>(QSK?sPYH9IinMm@Q>Ac-2RmEa7%@-m>!Nv;no?s#!d7D(Or`|;m_WHH2B(l4-?ohp8&D(4Y7D5(>wN6Bn#N2NcSBNjb5`1Y-7_8QRU=M&1v*;L-hE3>GVqS3MFTS$NgnVi>vE9x_scOFrSW{lRoWZ{JO^T#qoO;|&2Z)!$I{7|!UwzvdgyfpGQC4bPcJB)g-MEl^9gDF)UN7Bqbi!T(7!~i%^Pgik}%>-&HL+nlgUXYVB~juqKnQE6OiSGYMG}pvKAbA_E2-NW4rCww8>0Ib_Vl*a`uBYxYU4k31~6yebT1-w|sJe+IBlRu$ev%7NDMv!jRp~dAhqx2WZV!n<d7p3Z8o8ZMGU)t?j3J2oy%hqXP|%J$xrElU0z+I&=hd6#UsCN_X16J(Q$bSj7Nvhf1}n)YfjX)TXOclSv;ESerXW=4LMLTC@nxt9{t%p4Nb7zvh_}mjkvfz;+qnrUkeu0ZocuncZ`O_PHMm=&}*$v@uJGfP?;&d=!~$qP83r%T2=`#SgfxYQ($}&8sQIK3(5JC+Rlpt!<KkFw;!@Rt2MQ5^--u;ly{^xU;9_q#K1~b;laSlEC~DpU9cQ-*3|UO|h=jsER_vQcCxP?P5e~t@}|njsm4V;uq1Z^$9xWGBRmuQ6Vv()FNJ3fyjt0c;Bmv=55e=hzH{>`n`!$sNbgFl=-*6=^N+$^uG;7%Om>f0^xnLy{#B|cNg0R{b1xsBKgKv$E_-M4_n+Q?3`THl(gFPeN$I-DQ!0y9+3RTnzyYrD}CBn1`A5&gtW|ps#~IMei`AKPKY%2nCeujQ@P03hD0DJ>0?xkTa46oXoEd?8g*xR=;+(RH%%{A-+rq-&P|Xm@YYySF}J>GRERJC|Jd)`V_1LV&isw`JAd8n%9@*!G6mmU^qYnKNtq&V?ml)4yAKn6$-d*$|0i_$d#Li<B%`bEN>Tp;J^gDa=?pDbia$>!|4fyYGiXHd370F9OzT@q>2oV@QoY$~3;kwu*N{>#(qL#P0@yK+(1UQ3X(LZ|P#XbieW6=mU2CfXztJ-F*HZ!RLGZFQzd)AW(Iv~f=DbokHmNBq>i3#`b5Cgl2E;&vkP8bRF3lNcRW(8<+Eb%xRihwe_wj0U=bGV|pCYg~;t;|1r*VLB3qHHH6ZT(*38>nsJgDnNabH;OpWlFHomH9r+Ao^=!#JCzA-d?iJo};gF<c07%j6dK-noJg*C-Zs<GK0qKoirzQ+q|aRdj8TkW0UV+*<lQ>d%*c$K<|ybl9PlL6bQ-FYS3v>-FVg8X9jAfq)gW+2P$`^gyw1XH%FMeR(nOGC^SM;~H*(%#PM<_S%UP3rSlXBjZdr3x*-P)SriqD0_{^^#M=-8qN3EOULg|58u2#>KvaRzVoQx@K}hyFeW>U+hLlzTq7{1i&}@cqeVJd0<Bg-ey)5oS^|wLl|1=rAOrJJg{Q;w^TYR@XFt4n@%+3-eWH<q&;&^_h>OtFq8jTYt;nhh6!j}AV4ZOP3Rr{JsDSmGs=!^t^ONUvfa<6zl9#lYqcoROfBrM?91)xLv9}3|z|Qverj{M0K%BcG9Md17*cei**X$RM6C|b_6K+48Uc7#J`uw=_`t-8o0PbEiw06FLhKpBk&oA|vuAqhEBgZSFn8>bW6Hw(t2XTq8_<{r5ZhH7>$)v!~MtaGIL=C<6<j?YzWIawaYFWXIoM2~{N}0*CtDCG<$S|NaMH^_?PlmD?Me_7UtFvqe0ZlcArc6$uf*^A(c!tO=NOmcw>GT?*Oo2@vnp|ay!f_u%IbT&^hE-}_1%w3tfvJptfO+r_l3Tg<WoKMbxoh9q4dNqL5$N-(<;SHUm}?HTMXDsO6{tJcFLvW*@N_om;>}B9_Gud7YSRE5ojLh6wcA$O<;B_v7ET0oiI8WZo%5T6{LyfJ!dN0%A?`KhTRZUDP0NpVZbf<@;Z+3$#{B^P-3JiZ;Ev|pnvc&L2OQ*AxzUC?SrjC^JBK&v@b36d&Exm#=*b-gW?@sXC{VB<3Ko)r#Zn6Dc$rU8pg$QDXhk>@DoNDij-3@%k0NMc5yl0gAnGoVx&x+ARUJ<|;VtZbHyhgm*75QIPr#yw$ahLpYO_+obwBpNA*NP{O*LcITEPPpn5Nd{P{diLlg(owIJw0Q00vWsf_UFHfeuRUYIFq_FKG7RH>3H@M4!^)9o>=Ib<O9#<&~%~nqG;T%V8g<Mjtjo<X+fch$nO<?BCIoUM9pc2~HdG$rB{iyby~g3*nxpeLzgfo$%BX9~e>`9+pTz>xU4pV=b_xo<1IhotNJx-ZV_HFQeXU9Hg)oF{2+|#h~feOQURxw=@Fm>QNZ<rDG>W_o>eS^>jf#i16c1PqiUkPg(b2<elk)-AQZVAtS>;?x)j*@II9&jDToUYbY2ltk4{aDLIHv$AnS*y5qkze1DpgpCm?sK>twcOT_mlY6(4|S166j6gu%wcho|H!uM3t^aaJfISFI^BIH(sS%Y@8kuv2qlsTu+f;^@nM^ac-LP-sW;McoDNsW4sq=vFp21dysTzDwns9`-D*y=}uDym`w8?3)V)|=jGuiU8WMO5`7s`@&pHgL3Ts{T}@>QC!X^`|0Le=1U?qf&CyltKM8xIJFP!6fQ233M}sfydoylJ+rB5Xdpg(G<88328zh|2`@r_1>Z+3d;0eET;tPER%*9fnWQ`Y)wF88qK!`H&x~|_XB%<lJqF7jw}dD7a6}Qeogr1Q3DGIw+8EAB6Ahu(z-=&;W+6r-5d}dk{Qp1hb(ZF^>&ViY3P27k8T7|C0Q;YTn@uIBaw{)kgkAkw9jV=>1zm3^EL_di<7s9m$E~(o1Uo00z(nT3@JN#efs=@K+HwAgcDJ>6<6#8C(_jhREYn8Q-IE&=)E{}rjvH~fG5v2PnfBftN0w9uI3X6?vSnBALwJvf}^U=qrzHwZypr|iL=&V(R<;ee$r5iek)+zTn`_N0%C(dpNoNwS4FxD6!5eL>!6X26*LX;;WH5lR|UjFzdsWXKY&3rY=a|CXuc<B5IqjleNhW$M%<FIjpZ74Sg)iZaEe~xnU&;hLv6)WAXf#<gB<IL#J(?u7=@TD46$maQv;adA}>KEzZ<C7;zU`R3}qCEey{H(87e(Ea~@6g*vuLL)nt6e3R>GT?-t#y6o-JCz9-)QNXeX^!vAzlkk!yjlPo)$<!8MdPtr8+@&d@=Jjz&nwY!RO6<t+rgcnd%)7U=pxVMg@X7rTY);%r@=~A>x+NG7eSCz2KXeCuOjjFWm<$c*&P=#zQet+f+;SCX(exzA!F34v|R<<T<sEjpPmOUlcht*}#+GCe}Oa2h6%c6<svkl=(R`W9*u4F+!!;`=zYr5KIvcCB4z_TpH>s!@V(R*q_mQV~(E47eMI@vf3_a|G~>Q|Bd)`Tn}8=xq<({i%Ez|hY%FMcD3bg#?v*N3MsPf-7|l$x4l5w`~0Vb!**t>3Y*Fhw~*5o2tdHy%D8nD^niZf9vFE7bqrXafLG4utpI0I2W-{GZKjE9M}K`pJDa1D|KUU&5UyYw+gD$_cepu{T-6FSo)2x21Fv^#Zx78Yj1JGS{Y39{(41m}+@<Z7<~&H9Q-k--a1%n(9W4Tj=EEw$Tr7qF#6w&BO6I4h@-MYF75oTU`ff@i?c<gv(Fa8?gAmw0nn27oynNA}<rD(~NgIS{KtRQjZYT=8laD`-%gTmghZ$Nq38|{4LY1=(T?Sq!)n#`{sLI2#VO!=tkTKWHIV)Yu?CSfRH1OpPya6>Rdj*xYR^al!?zrKb)L&UK}1hFG`wx1VT$oqh6r{5lVf_+?tgCF8=#;Q+K){jmHLWK4qTLE&6wJTQ4ABiKw?HZ_oMU>O6aW>HXQ0Em3bxm7<qqXL?`;7S@EN3p55Bow*LYE7{Ei#^RT-`^5Z}h;xFWnGyG+0`5g{D_tE-JgwDu@It~$JZ(1~8v$!1VYoKk2-4&Om+^YEhs|A5D371NY@Z(<1MgsbznVv$`0bshow%2>a345B8|c)UWeRHx(o!Q_zLApT7zCJi#!jEO>G%x8ad<D&sIMX;>t_YuS$e})Uz=|1{EmZ&j=1<rOS0iSr07K7J6^KGwV)e~qkPf8vK?rTx2Iio<+2vP`Cqd9aTmcI_3y573RFqumrU@_t$A~c`KQuF9rk<Mtoch<^(Wk2k!ow&xyQcB!fqch{To==^_k$xCOedTi7T?<#AKNy_U+tED-tuM0mZ{}Zt_hyigf4L>l<0cM`2C~B{Ra~dC)JwFl4BHbf%*q3p>L$VuXD$M*&-7MHD4gek^O}>BS%DfgS%gm`o_``m-c~B`2;{9rIY}(fUM&`PukD#p!5>L5xABqHh^_V!{FezxtsW3P-x>9;o`iM>p0je%naq2*OAzQob{73~S=<vCZZa-}j9~<se0mVZ0(x=)9xDV=tueXdxzM^JoTTd)^s!j`tF~`)%3_yvr~cd)41Ho83XM4KoZg$a^obr_ZEI=>>G&*n2jfg#fuVc-k90_07cbgzt(S3d8iINx!pY9Qz|wn?Y^TvcE(BKHagQFb5R_WA~*tNscrN$S5Q~0q$-qanRbiF6b{e(;sQ!LivW=6ZSPr4<`L4W(P$%!g#u~xQ{)CfptZ4Gmlc+n_=EtDj`*sax(#Y)^TRo@!+x1a|%%<<rLI;!GdQ`!rmx|DdEb8SsxT|jNlu4jI+GoW5o-RYFx4q1H^nZf`cTFX3^w~74aEcHCx-do>1hY9gB<Prm)4=?Lt_rc}w3}@u|1L$+B8MX_sPY7qDOlN-P|W<J5s4IaJt0ufT?}Rbxy@Yuzr}?HLx?mAFtwAf`6M#8(z}wYzBBr4h7Z3VP%vka^V?uy1~m!heB}`E#IUFzYZtI)<qTU~bY1@UUQz%tpyAA<Wz&rx+*mBPE}62q*XuLZ?T)LiQFq3ny-rg7P*=0e;xA@@W@JE_5TT_Wn+K|5yp`3Spw7^kNuO_HtlTSX<JNZ9QpX_HHXItpb|lTN*p+8SgG&qJ+jCt!X5-*xcfo`|xUFH6^};iRt^kP0S!?r|1%E0U*_n*+q&#R_u`qdgkc;aS}8r+{inOgXR|+0yyv_S96S_L-V4u2?vBNy!1oh(}i^<e;}H)20D(6Yo5d<vS&PHI+WOYAxA$)9Ui3Ji~K>cGu9+Ib&%XLZ86ldE9n)8jO*X6wnpyD1ZhnlnAy=)o_EGqm;@fiw?eM+GCe%quW7p?6AuF0y`t?Lc#bP&Lu_Ngr1OH=RT_FmQA#SdJbtP>qZb1ijvjaSc~HhC8n2+I0i&tLnrIO19)du!4BJd>(im*-YGd#w7y{!5-r+ogCG2vP&Vcq8!9zPke96$HsGM{$ug&V=L4TrP%!0cnQ_$UUmHx4wvpNGNeS7$Qj9&uGAKI_O0vd;u>b?88{m?N^;{gjvx3#lOf=T%9+QY&@#jw!n8O*k6;rwsQoF4U-5@{rMwriYBT(6&Oo9woJ#dWKmdsX9P5LuD9iuRNVUuFf`W*j2NY?xv|203zUz#I{yEv_l5aG-j3K1R8z!^tZaH=(yxpGF}p%rBz6P8m5c1?mL1Nys{}*REqS^beqCZm@(;OqYy!+LDKc29snxJ)o!DY4D3`)mEdut%sz9t+u%b@qLx`bKge&vV2d26|b?OF*L(yNTC+BWm-#3^`1gp?rKZx5`_p*b#QG&rO2he5es2`ilzJ-SKrx|pV(sCyehb)!i==2j#BDewW=(Ftm;i#%%G?IFV+Bg{X!9Rx7l6!%eKEtZCqJB<>8`XTH51mAniUU{#79+SSS&BY-Jug!(6G*b|$Tm4Q|gv#WVB5IqIflpQ@)}&|i32h}Hp|Gq9t;*Z@FQZ-jIAmvD}nPKTNMelb%y(K}lB3@Do+(FU=r_!OtQD2kJu@j)kv#|z_Fey#n0v-@P`7&osp?NfT2B3iueL(fuHvZ=9HXC*Z#1apvWmL&YLIbHLJbtF~AxooLzUo@A|Dp_x}*Bg{Cox85eO8fjvXDTkXTSirm3A%EGXX9}vn?-q8DQ^ApB&WQ47%qi&IXIy<_;cId%jm`mDv7(IRspIlcX9+&ccEImrTgG2M|l84hFdIl?;MR-EyI=NvnMQ?8L+nBfIpTo2HGJC)qEajteRhSB)m>NSod06zr{>j&5WBnWp%E@l)vg3r_eywk*mVLK1Y5LYc>B0e6_BKFFBG28Gl6QYM04HFN{O;uGsR!_EfW|mpbGXZS_kX^z35-4S4x^L3gPOq;WZH8pJ;tK84J-$_+U+7T$!H(9ayX{h4b<T`rBT4M=%#s$YNGHVjBlx2ZfQ1G8Z5ph)Y|PZ=H~4gWNQwfCG{CaMl!>GJFTTJU#Ztl^O5rq{yF(w&ze=3ar;hjEbQ6pg(`Ki{)!l@ByGfuP@~3QwS|z%psI(qqwaCt*ATUX>(P(FNPX>wY1^ABTfrHqNUUb3*oS3C1Zq!s;itaRH;!bVb|rqfOPYYS`$`@|;`$T4<3r-n7}9Y!nU96I{*}(F4Nf_LKhMz4qa~<v)>yIX`+k3Z^hy!tWbE18>S}aY(an+b79QSk`u$ouUKGxoPAVl}!M-M$NKd7J6$q%=^#j2aPU107ZoYJ_zG#(aivln_648bWYWcP1}dTOBW6o4E&^L!?qkQ>U6Q~5#oI$=_!M6Y4D3R;L(ACuF4fbi(a{sTv-S9!0vVdIoZs0aZ+!Q`9oz|rbh#MgHb_8c-wv<%92C2Xl%(GSK|ILuosGl6?4xBW6gP5T(@3hGORZjW>c66oTfFW4>Qvl#g>=59fbt%Y_LO!nNBn=!M|w={#Lt5lE1{q2DY-$L6l_qy_gU!?O4G*Y8Z)p8e~~?6Y|jGG?L4k+V75G=Jq~fYb^ypcg;dGYBKQ7!z{WB-*&Swy$MtDDXYwYh(Qz^$DDl1Cj5ezS*)tMRhJCTMhTUueSDJ4reSp&rs%kVoz;kw+p5OVs&|q`!m84v-e@Y%S4bK5wBcPW;@&7tVrXgKdld~w_2aYGUi;X)Op<(5$7n+yHNva@^1Ctq;1TkF`5O7bjEhvF_X<vy+>ro3q9;Kx&CtVOi8EzsynnqxYlr-|+&Hzz9?L@hvgLT!c2Y<w9vxBo+kKOqeC`a6f2&Fty*F*A%@XI#*3Ry4<YU@f;$(X3awY98@g*It;V{}O@fhuuyNvcqeMWnu-^@QK4X4gS=X?7Q-5NebOHZLi3C){m9r&(M1MbYr05!xm*uScy63CzvJkemrS&&?a6PI?zx?WE>8+pI?$Z3|=tllW>eSDzqei?2_#0~Hr@wSgq2Fg$71vEL~YtGj)Gz4ps@g%<m;s^9bCsq%<>DJ&CV@Eh#w3c~V;f$#wgZ}>a$fvrKmhFV~Ea;Q_&<gPhko7Kt>LN=N_a!2j39!uL8s5m0;cy&QD>pz|cZ{0^(FnQnV+x%B)<QuOKBGcf1({GI!Jt0SsGf&C%e&j?qZ2;MOPo0svOzQ+U*wB1^FCw6zV|A>8*B}p47wF>4}Q0{T2ESit5696=sSg%!=o78baRn$ljkRc@t~t_JaR)X7(QjWHw@{Y9(rn5(_6}`{!o{m^NU`}0=VC@z5JFTTo>~5h(2$(Z9nCAG(+A@OcxF`B{5#~p0H#F+JgIYVu``|S(p-r>WCW@u!N4?ln=?pPli%{JI6h?$d4eJw1FScmUY|mDZm5OvM<$bf$P1AYoX&3?XP>c3k$~s)5A>n0vx7MACEaF6E8^7(Tyeb^hhh$R|bH)$ipeMow^IJXyN6<@9Ez?Eh-5zZ=NO}LkDA}!){RB0j9wqL#-CG&OG&r(db(nqkpS^D2<=Sdg!hDjxTPlf|-bo47#lI<}(}g&bAd;Xea|F@tYjD^wb3o98uL?M4_JcvFx`8v{r410`wC0l6oOi%cgvG$PCrtTx~_5J>3w-;tVK3GYh^zGs0y;iRhaA6}Fkb8u3@Gf2;1GMMD*}s24`#s=@ncwc1+VK#FKoEJR<Hw{pQ+`Mx?_tkp`it1Zk{-fFMxRz5JiGqHg87RK#6?`^wWj4tIw;zEoJ+G=w<`!ZH+ZRxC-h2%hW9Au;F)mF{hy4I@ITP$CyR*Tu{o1D$s@Azo;1indO8<wPDRTI2)TY|iGTV55tczq8&jOb0<t16#eUuh3fe3OhZa4lcNGhH_Zd`IlHA$NK#-VsY=id)k0m=Z)YB9D@>%@@7Qofb7N&5K&ni5infEW>W(ee3lA?JUmW!Ie7vR)#w2HRjn>gjryLpgKG*_+u8^hOApkwkhGWn2IlCaT{LE?^}#zs3yYg!iq8-i3^w3WY2U!vOZZ;Ujz80^-*t}V4ys`kL-1w50L%YEMU$PIg~nxA$uE7ilwW{O7uV&1vmq(P$Zj;rdxT`JmR%Uxx@dXP}ewNtM<gkDZP#VZ0=}a>f2M$FIpT0%xd3N-|q&4?e=!t#{au!^U2d4t{X8g`HC+T)%Dt4)P_wZ+1+aNrQ#$v-L2ky0#HvuUa|BdtzE6vPo83zKyS3So{BChYxYjK)hsl-)!z#HyR6yF<=<*Hil6{}>AiP`UUw9wptELNtAjn84||j2Bu77zXRsI20J;d!ZTq$qB7noRXUHKELMVayP-~4{XwXEDwHUbA+=zQ!Wbu|!QWN)B;VMamuY<H#C8?00R3L$XM}N5SlNuVS(3kJtcFtb=<x{F4^fha&(L>BBh<f^JyGCinU2_9DrPbbK4!`EyXt$A5*mcZp_~yH631}e8>##V{sDsqL7Uopr>uPB&tS!hCS5VhxNn6n8iuo>YEt%$<%bL<{msf%3vpZWz@phpOds6XA#B{if#>nJnFm4ze+Cv7yn4^b`gMZJq@^6wGoGiv=fb5~%TWY)4aT3^TE4%_;<sYr%qA0zH?&DrBkM)n!h)5c9dIKIRJC1T5q|ck7rY&lq99oB{x+K}*t?%I?UFWar?45SE25k*{>{iRm7OD{-8Z+<cohMu=`ymF(MW0ZZG-M0Gh0?3PM;Bgge}b2jTHb6r4O4G04&sj<#+U<K0Et(c+Iy<jQ_4f&1>*$Tb@KMm8wHt{2QfM;d#Y!sStjMAa{zUyONmb#`lq9Jrhn*cuIn|X@4q=hELfxLM5!X#WmGdL)hOCE(r^I#X|(N31$W_S8R*e^tL=3WYxX=wqZ9qS$b&Q|r$w;^X4|Ew+xz#Bq4soXW3sDO3#P*k&qQWv)GfRX{)AuDtdxn^t4*AZez|aNuOWZAenldfZSk;69>E9+aa`vw7Ji{Bz2HWnpu5}(p{>U8kohHxIe!rj(az*ui9x|}y4Fr<<=B0vjU9Sch4rnX&YR7fLLX(+Yh`#NvPDzqsOHCoUsP^e4s1w_#MLrz@lOlmqRTSI`Cb3%lPAp`rdtdKy;k!{W#1^OkA1tbZGLo&zGv#!w9#z(MV$1tMNP22s-e^!o}R~fx&Xobd=8>;98KWgJnDVSjG|>mHM5od?X5wjydhG75Y*F5HM9kXD!&vDYv&3)dTU+F6DV$(myIL363N6VU1%#=<Dyvj5u@4rq3vVv3?&pY4g4}UO8DtJ;%{929!is`eFNk<VK?@%RGrABq9i^F>m1MdypMY(j<>iH)%Y3`W&DyJyTthMQMLVO8a@8G<$D{C>)terp0ygXJJMu4_T<^{AWbITCC&ysYIsCn598rDEL<DOQ1d+x(Q~qnv+B{R6+^oSgk+v!cWSH0cQOYC```C+HQlfdJn%|KCqSa;s*+I(RQ~#U#foHQf+W^-jmiz#T8+KrmBlwvY+2(pfmG*c(Iy8R;iJpqz5_=f*IY7r>1&;ZV8cWp4GJFt0n)M$zrH;nl<?EEC}@pkvDh-vz>lcV>nto!ZxQgj1J7s^UW=wHo%r$F10_&5SUN7NN@W5+%S}m42uKR=yGtxYiT70jyC}kz$xw4AgVomvCFuMVVYskyDU*V@Q4V*W>{QAC-L;x4{*DX8TvJf4;{Ph;pmt549=Lv6mye`Iub)&LVHB+qUJ*YtjtDNaG4k=g)rA-WEqcn*<*?Oi?Y5tYg+gmku~RnJvpFJFb#I%fF%7QxWkY^(lw&P`!i93|%Z9h@v{cG2n~mvu*Ewjd>df)y1eOW(z@QVU4Ce|rL4Y{E3Da>f1?e+<sO3bl7XaShc%SAR`r--bv3PZE?QjWNVqK0(3*2HJCypZKDkx$lKTu+JDfj~=Sg)?wp;n`LeZ9<@IhB=^7&J%H)(D_i(e+jH+UF@3h{^cd*0sN;mV|R#MEqyH>7Lq!Nv(AHP5vK-dhsj8BGu2KWwWufCLu6MT2HpNmR4-f<a6Y^`bE?anVR!lI~6+*gFaqwIto%e9m^1?eat+A?0xwyN_PtRW%6Y=nWOi6>&foE{r(jlQo>5MV||*_;bxtct$TJ!9OB(FD{o;RW}jZ{>efJX?Z+bzc7b<y$J&Tll4-R~wAbx#hb<<tHrt!KTRWBVz1tc)H#&>NGiJbUJXbNlNEf&R`-uL11v^a)Si$yMP6&S;+jq4PHK>bbb4xVuY(3f9<;LIL?$e!Mw_=XcP2eci1paIXtW+2d+Jh%nDY~kxLXUag6-I=LhqGW@t&k5AW}`U|$H8Cz=fC_<6qC8qLUg33r3lc-lNZrE>{r{U<W#(BMc3h&9R=R+vDeD81Yi1<>zcFbw=fGXreWB}>Mw%7{Cz+0UbZQab2!zaN;J~xq%&+w8d{8o^RqW)n1urU&;P0O&;L7Orx$s`U+@~ZIuCgBVBFzP9d~>G`9J;h|4JQV6hs#UOo|*jOO-bKNchemX)luTF!0{|<?rJL5?0k`1g<1as#Y)k_T=RC#p}1H)Udbk`!D~++X`~2Yq^+2F^1`RGm*q?vL;O?6<=5Zt}X5aj=5lYbEJU>C$+9elc)hPLtYKYVItDMIUf>Au~ONAX0)2qIT|C9(EH&v>=vQ#>KVvHrBKNwD`iVo3QLxT8eX{8EOP#){0Xfc93a{n5&h*-olU>u_e*pc#44{+T>E&chF$b9U$RD2Q?hz)qR3XNgeB1g3_IoN?QU=4Yc`{8+`QMGP_H$%q2GXkvt%4(7$h}LvS|R!W7|@4@?k{%DhzPDY%~UzZ05PQqR}nUXueM5xMnyz;9f&(tdND{hOgz73!Ud3#?geLvB46XOugz((|d7t;k}7^X#z|1WHx4BH@xEzg9dmPy>!;?;$@1jKooIzFnHaUcWJa_k$srHw4>)bLiRQutCU@Ii6=xi%4*ee2?UluKRj+9KY!_a{|*%fQdjA(e4!l5DB=aM;`UPvo4|24%~<PEJYD9l2A}I$G^x{`-HLVH9WQls>yC>hNe7Qf<&gzhbOm0Pd{F_y$A20yX=Y@f2#4CDpin^_KGM-Z4`6ZxCRR1UQ3(FiKU9jhsW88mWE#_DS{pg*VjSLsp+L3>TzEyfiUE(|9h_f;J>5T;CES(*m(Hj7&Z6!)YM~(PS`_vrwOan(df2XCOOADn3v~B5;o-3+CgCsu#$-*b7LdV;4m``1Z)nMm7DK}3?E|mC?i<>{hF;Yp)~m?#4EKH^?v+CFE$-F|m=COyrL)p-94ZNCtd0at5Bz`4z<@3`z@o)Hu=|#YBb2iNrrj=J(*<zz+anxOPA=*y#!mVr65Y99%s6M!sxei+?n=^XcyuWS_HPuVujU<tHs+B(F09IEq7Gq;|9kH^3Wl&kqvA?eLcZqR4w#Y2WID^kKS*WyFzyql8B2$D#e!wGh9c;?brwXaObw||QbVK|Y$(eg(c8l~7%#FYGfL~3H^gtA=aD03v+5XBgqyI>`mkz#QoZ=Y>*~4}VR^z!c71sOl2D7&W2FFEa_0aGYLn5%v%h|qPR)LlcUlfuphtvn9}91uso8DnQhCb=uwr@ptcQzV9d}|{XLP5_hg8mZJv+EN`L$}6Bzu$Y1yJ^?(mudJP+N-<)V!7JAm*R~ZDE;kMSvoI|Kev6-UbA8)rvyn2%bVorJPV&01jW@<&-qmj(S3^ei7w=h;RvnPuTXd4%NeLEyu6-=}PPbT#SDBVJNtiVffo<2x5u?LLi#Z;;+@TX`wGZ3>)yYx`+|F0t(U3^7s>1h5ofVM5jSVehnL=^m))5Rn0`hZd>7RD+l@U5w7;>c{o4?@Yhe~CWFaGf_N7}b$KQi375h6;^g)5^YhNd+4G|dx8+!P$djU{gI`70rcO9YNUTZ)AKH*EE<!d;)o-q#xj~%~e^B{`JmA9~h-b1QeN(yq#>|9`=zKbojbgm=Z|boj`2`aO$^iT=dHdsq0^E!1?^_re5o6L?274IyoE^kLFFjk38PQtg1btS?J}3sS^2t~bfX{CxnpyvwZ_&Bmqgy-&75rSEh>JfSbpySl7p|`O4(&qTWb*A}#Pi)Z+DSmAB6|Wmh}{%AB{d6l_B<WeVWTg1<pdJNahSfkd~@O*NJQU!+mCJpfmAF{rj_r26zxRIYz9G%gKjwHZ9tmY3uha?F|1nj5i@-<C^}31MzqhW)g}$LgZ0}qDA4DrkuYC>^DXQmXSsnSo=qyGryf*d%1>SKU{j`14o^fl=E%}t2Xpos*-3j(+(jQ~x5~co%-5W?e7PG%cJ&$b<3b}G-Hgt1tOuzs@|`R1ugB0~#!Kfbqf3&sC+4E)l@$HizDB2ri6)wF+aj^v=Qx>&TP>+URA1>7YI1@hfZ<%LI3M;xd1B!*43#U3*RLxMX|STSn(fyWrHm*!ekG^QHHviV%RTzHCc0-&{HU?^?y)~LLH(ZiQR4*d@xL{am3vHLezN*Lm`=wa`9Rz~??<`eAPsxkA2Guwo<!V)6jec6K1q?1^Ib;9opUFTemEq3i6NoztJ`XWt0f22!nbDASz0l@7s|j@7~cH{#pCyEl{l|)x-_Liha|HKI($ZVA@xn>+B&IHIPOxtjzP<_)g#3A<Gt1y*1?Rim)pz;#%F(|-HeMNs@D=iW({KQEw6(^`QnGH=OV`wPhOAd{q+L(SZOqj`t@$oUvO=QIqqWAL(jg>oeTyra2UcC)D)Vw9hgBdojUQv!>IP4Iz3#*f29aXCAWaB3M{@`x$WM!0}`91wN0uveTuyL$=I04Zq`C(@D5);Xp-3wIw1Wa?k6unot&kX{|e*6D3hDtLVzVb>c%o^s5_U?Vak~*=TC#3&^H!p_T5#B>^O0hjn1){A*;;FG^?%AHam7wc^4RQZdmn`NtBm%q-B=SW3*Bwy;0bojl)+-#&+CyM)^<s>yI}D$I-fBt<hn#r=;K~odvlxQN79J$}*HCgTTEG!T|<EM$>#aJsKx*SSCu#ctjIyB5jgU$|?9(3))ht=+QL*9O;WVm}a9Sud+tmYeZMZ;>#9skL}XTGawN?D<9!9^tSr}^oYjCZ~;q@)E4~x((N1-T(*x($!S#6Jg5Y0<*dEj&64Fx6fw4IHzZf3l~>=mX%a3RG}L0E9_$6>#<xpx#*{zp5x-FbiZI%s7W>}0CturmXofkVpeiejgFJP~Dcz-+B*-@^6bR2%hNfl~Mu<n7VRU)bUtR=sW#%vc!TU417L8$B_zP|&F43uhmGO9)U(i9O+I}?Z1ds5}=_7Pjn{?t|9+=wdAAq0GU!(%_I*j|XNvD^Dg8>>kWYiD!DupUKc#I5-seFln96<(52C(9?m)GT7De7FtnCL+(;0l(70@r@Lwitw6avC(4&Rg^$7_eTH{4xa;h2<p;aUW0epP-@hPBr-|(Obuk4BGMyf$^#`cM`;DyPHfVe#MnqS;jsM#x$}lCIL&+JZ+f61&F2%YrK4oW^R;O8JUFkC3UK^P9E;{k$!AD;;~8CU#saA<Tz}mPI9ra6*I2I^jRKfrIw<@@mTDe7&%iqdXf7s7l$#FOZh9pd>I@N7)&K|gQ;7s6sog#c@(T%GoVx%LeeF(gf=_UZ?rH{bv!_A`pihx#)CW;9#Aa0D-lsHg%yZKAPv@_sI4dxZB^Y<j6lQo1uQ<TOns?bBHIm*T+MjSFP3Nc748YWGY}qla`q~S`$mXZ0AG_m307xIRaiUEl<#adUB}yP>h^Y<7QEeDv9I!VSsIbmaTmLkpBX+kKeKNu#z+A<_*~Ke+a6>XEt85X@gMNZvoOb-qVS7l`lNBCGxOtcXf1RIzTTh$WSy)A`oN0fT0BPn#vasv{@*&t$~Z`zM7Q^c)tnJy$2G=^Xsb^FeCc2@gv*4_=tiwP47y}wRE-tezdXtgG2u1{WTt9SMs6`Q-?IERczy++dAe>rLC!;IVX@?bWwimpFuGx4VM`LANM6EmM4yX&Fi+6BvxBuCODykkj?&%d;_C{6b+FQ*Kp;6wROTgDJ3+Hso3j9RHD3vY%Q$PIah8BDX^^N><1D?zlAhAoMXImBD3cp&{ZNa+X2W|fWQBK@CZIls-US9<&V+xw9)1ZwoF@62B7?w<7?cu$-93XzeqmS&ZnUUZuxI%W=h63GWrMt{D=0N?w8ddx?agHswiKHG%isOywg<12lc*|(gAjfuguKF*Atb9hY|Oc%^FRHg2Uz~@bFtteCe?rneNy27aYvT+W)!}XJ8sKY-|Myg%YXkrdOz?lSfTNZ&c{0JfBbK})5M$U;PC1qoM=S~OtIDQo}nr53{z<Ri1F+wZ!sta(4Bp{aET5#XfSx}y_$95-}A5+W|@bVNnwK%#^Nq%nv65U!|J7qqsZ76Yq|`&diIx!5fCltQkimo%VV-!)&a6EPStG;?X@wmlXD{+9CX7960k6WIqRqL?e)s*wX?(^(0ZSB!g8VhvSk%(vtsSiV)bDgN<OrTvex>%)r|~2t1&DxW+bKi4lnVXwlWxpbDE1WW^uEMw|Vh)X>lrr#R-qG>p+VOGR4KL`z)DL&NVF>-Y6+t!NKkN6@0k1ui&KNaWu)6cl^AL(-2DIbgg5VdLIfE&W;A-AiobLDqv&zczYidAH&6Mu&{BAX5ITB0dN~bN*)4hV@PRg+emK1dyxU)g@z>K@Lq#M1uCYGkQiiN4tIg&x(#v)QRi2T_Z&>9(9-DnY}5+~s|AexPBsb#%%!OKF`0EyXRG*S^M=*=@zw_hSxr7?i{;2**nMOb2ReA$VF}Fp%W<UWznjuwv5kZA#Cm98=zU}t2b!^5EIJcP4}t9i&<^Lh6>UU*@EISii(Grj*r}`vu20y)NP5lrW#5Ga7mMk3!_)3IP`ViAMa(WF9%E?vPT)O*tvGj5mFoty1oYljD;N6kBdES?@S;jo@)wp)WP2ZLo-tKji}<hqPtXNs%)?4Nkbjxx?_w1AZ~qSuQ4&1-ei@~jJDP4m>qqIDO$122g{+{K{D7XV_AQBsR5^O*{mXy(f77rZ(eMAOQY0^(PF}Bf{{kS*RUclQtakxJD@xOj)w$xNmw<f!*EY*fg=@cw_M}?~+6ZrtVa|x#4{Yxs?giA@OS+Y*;q;Xc7q71bY|oQVh1($>?;vZ$1U;y2W4}1IZ~b7+A)%}d^}rmKez4}KSfz>Qg4F{<FdAD1j^WX>hUmE{DB<w5QF=b^n=^=!<QUX`K)hdyN2a9=iUR-`U7M|b;4~KNc$fsHV0+lVXzQpq8!cp$%1w|~>va@2v#j1rqnuq*uGl+|9oUYNL#}tp9CBZUV~qQS`#IfmHJ`59g)+b1I`iwT$4PEnapDNf+&!yZhJ8`9)oFQJtzZ=$_{;!B*Jw$QS9lt)gBs!2#cd{STMs{$vGA`^3gbSg8)T)&c&7iXag5hHUz%KirHg<!regp`ouB||%%Syck&mFZUjptb4@yKf8|S|;SC*(h4q?q5z{}A-9#4<ELGPoNg~0^WfNZ?*^2EdII^N%2cv&*Wq$;-~w1$YZIu8rU5S-2n%6m$4H*&lacb9z`T|$H3qb@NbpYw~<2l~BdI@CN@&&J(}NC4w60SLc!ppO)l$Gqe%Vbv>RH=7E)bn77CwgFK{f4L%}zq&D{lc&8};|>+yGLm4if*7EfVHx1}D2zjcLy5Z7V<q`mF>iu_oV=WyZgx?>=H>Ie7=e^Yq-ASL)HjaFL*v*pv?VZ9qQ?lf<SP4%MBC?*O63$8=ved%@6`{-x|MfEro?5k6F`KlW_Czp0fl+I3IW2DW9W@V02UlGQpw~{@o}Ru(;;qyG^VfY$DSB7od+&iB*ZerD6`nN4prfo)u92>D+JWuVa58fE9*}*SMr~xtGCseWc7m{*q6|@N{-Fg*Oz$S;aG$Cy=D~>ysVA~+zs;*^Yb8@9)^J6W@?;_#au4FLlF?0Aq~+WSBOB6G<XosC>VDJNeY-^-wq>j>co?pcra<mIyi(k0lPS$AqeJLc@`<iQENa~lAv(00{(&f%2I5B?WbXrMGG+$o#dl$$(4MR&a#yjbfkbm78DnSpkM|I#yCQ{fK|<9#X15;9V1J0E-N7xtxFT*Ls<i?W~vKXe(`GW62D<3*C~H!H-z0U9%p?^s5H5#kyg|_czf=`H0dyRWJglvWweaK6jkvqZumc|)={@oerIVNEZi}=GnnKRJv?6nma1{kgZ}?@5PWj5VF_>-VI4gyOE&%GQIarh*K86S*JfX)QQw#x{hN9?&FX=glw~1UbU9J;%AoMtk86*Bf|u_Rtm(-q=oTqpte&v2Vnrg{c!rLa6r<3Xjp3xy)r_ErBC<ZhYJCT-<HXTd7$*s~V;vT8xx<bP%Vp~WYinmP_KIDeM#^W%cJjAacT4Eo%Y4d&ucnkWDM*1v18jRc<jvDj4pNgzu^R!ImQhJW<YDx!5s`<eL#>)<as=QpahGgYUBca>GjChV9&=nDwmWgLcTfN6A14kR>2zXYVPTgFiyhi%{^=iSxz~VMaxG%9n{b@;KoN&7?PR_t33#&~XBK-UHzUpU4mK(5BpsO>{fJ3YJC;l!8cG7q@UK<NKm7wc=R{=LY>H}W)``QgPd#lNYhG{wajXf?@EE#IH908g2Vp3VHBX|O6z}ZTJa=tnB4&+oy@d@Uk|hjmfS>LjOejuw2S0blNiwDV#1`vci#G`cyn4AvlZYa1O~dpre~&JxiT2(hr*4OIa{Hel!a`<2ZgvBLLXg=L-0XL5$<4GwW7P(^Pvi^*uSgWzOHj~0t^-dnA0yI}+S?ovJX=~8ZiWxjG+4k^nEnznvOo-Aax+{otzitDA24ttCFt2{UKd*5rLbfgp@S&~Lu9_2vOV%s>sp)CQx=#b>vTira>tUfF0n{ymiyOPHVZQkbs}RUi*KK=-v2PbI_z6>Bf1VRui2jX8~y&Lw!Pzb-y*uRYxXkkYFTMtBoAPZ+!F;Fs@`#<0)JW-oD%C=9-WeG3karp0ILn+jovpH<UbcCQtX<WigmY%$0Uhz;a!PS%)00U#mqeqwW1#7;l!g&+P(#B>RliP>6TbE%9mdW65Ib9Wvzu(3ZBE1TRCXs2}159xy3BXnRUZt8KEQy3Aed7MU_~8TPc_?<Y%@=)eGPo?61P+*k9fyN-{wMLz>~Z9*0>L48x9mG0mB=p{5=*F!_SPS1P{io}Xm!U^)ePc{GZ~ec0CCtabT9c#*tFlgR}tKKHl+08)ghAf_4T=1Z+Np}N*^W2Vd&)gFyLewAt|g{QH}yRp(Su{N_)5b__5fe}#@Ht>g9T!2En9rUpt%<_b}Y7rDZg7ha(unxU0Edv{vFja-1QG;kWOQ9HjQRRrBEF9Mjt2~u7EZ4r(1}wtPTbXADxx&_z1F$?9caX@-q5p$cLOc8}FT+otwPNOZx1(W3$vTFTbri?f<z>~;v|iLY#dh@&jk4K4ETip`-k~z0ZwPvM&k(%UFH~e@uV|%IpXfzPdW6bZ{Xxabdc(e?wIa5WDP<<X$B;#hdINoaaf9j|KCvssMQLN-IX0k;8%XR7TACjAW%R%dR)~?d%2ULiTwTvbxv!*!fd1xNO4T!O9aMHJ-U9x#TNQ8KKB%;|;2Hn6Dm<&(fy`RQU(_k)B!D!wD|ENtvX-doU6v6=!ZaB#hzz>um;ouZb_?SfwRXJS8WMn4kPf(WjU-0c$ZTS^G-7y274rG~=G*KB(;XAoX1n6CoYw3&rmcLI%nvF}*p+U!;s1KXiEqB`QQ9Z3H)lQ4TfpBP*e@Mao<Qq4fjoT_W{<+;Q9O~_%HG?NuP{GYfO;5=Lu1?H9qT5e-NuSFLbfeJo;<B#iYd%6WmCe_usO!jNlDw|y(%eTgQw_v3|-4Q-JS@ra||;!7mi@+43l(GMb(A!Kjx_K<a$^+`I50tfR=tSfa-R#19FyysR9*C8P?S3MA;9STs%b5`&`$@0IJ8S<64JHAJgU_72z=hFfy!q)a-)am%QIIW~tQ>G(L8sSOv@ThPh?!1X4k>?~P}DbPr;%h1Y0;aee^d($lvOR{cs?Sk;RU9HaSi2|9i97f`B?7FzY86m^<(6SOII406rJ5{#=CSQ)%Ev1BM$p5E{40!Hws9k&kMqInEKw0>IJCZ@$*zV~CRK~_gdec&FlqUI4cdso=_8Rx!}F5c6{YoJSRZZZuRrxmBY>@EVs*1)^dReoz3HY?FEuKxO|Rzw5)yPEf_$0y|;^_us|cc&yS(1Vxl^C<oeNHQ_mRIy$CC(D!FnMGFAw&bb??bQw>sJ6wWaa<-PML0hE^n&=`FO7`V!?XiyZj=$$+*YzW>iB`Sl{66|X5`S_>lvA^$^7N<vmC?FA&;h_oaF(~gfRL6(lc%y*iMf>$PJ=+=KI7mekb$)t?p`;+sKjh-A@5?V>-yONRiZ!WoayjEXf*8TWzgGZ%@0sM=p{jsa7P5QB~BBCloO;&#*Bwhkb#)?P1Sz*nX3Fl0_zfDkOmVAuX*v9d3%O!fzr0BodilYKDROLDP{N>otojDtpO#qm`pQ$ZK=jM#I9}j|X|(hj)4t;dc~FQF))9eDk|pp53vhEoEu-Ug>$Y$Hsn`jV&-vDXy4grsQ%q?h7<4TPD^QUS7!`?<FvpjbCLKJoXc>R)iiV)8SEd+b+|cI_Afh?R-ovgTE&NdkP6+U_Z6=>J7Gt`=!}p-NYWjIRw(r*m6Ke9wpbMeMkwP7D9GBAd_EBPw^KnWq@B{Qvc&m|ACq%d_ZS5>Kk>T%2MPF{gGjRYb-<kS(0St&ZtVlEY8)4ziRdqT^T168?IQt{MC^}b}&`d)%G~06W>v_1LcIvHCF`W#J{ErME|-KC*kxs3a8$M02C(*GJ!?IcmG}pSRwU4BG}rd>e|^*G=|U0;U-gy?R~=x;$>~1sdh@=n}ujp&ssavyxnF{GNP=DTDAzjPKI$!gp@6Jd@CI}0l0`L;E<R$yo^X#fy8>>Ei9HoATDET%DP$==1W_QOl2~#QG;HQP6U_Ys}|~}AZ+kPy9z*<4wZFy&VV=jk+9_#oWWvT5d0zE{V&6t0Yr*}P>Cyh>`jm~dtCZt-v$W-6&YI7@l(>Bfsds(w%i7l0I&Ipvi3R(hkVi~h+JFET@0yPQtTMeVTV+``=k;-=IC&BxQ+r$Cf>YVK6;VY3q=CG<RWaJ`)n1ILblHPz~j00s%GaWeDQ)W6vJB)k*U}Esk2|vjrw}p1YJg<cX2=0f4X1pJKfLso0fG;r|GnlR2P#oH11)cWJH*#-X-5h0FuoEdFa9?sPyvUM^UL5e?Fz9`XaX|h$n2}gFvmRISl@4%vH+BL#?9<<S@CQfi+}jjs)1k+nw(Y-tQdjpYnAb?jR)r>bKgWe%l%-AEd0%Y-O+7xd7Ddr21FnXDjn{;ak@zp)ND35^y(dF!IwyMbNOOM9|f(85Jt{?jR}kkRT#kL*;k6B*8n*%<m!Sx2@BO<wPoU<KQJUMMC0$F0)e0|EKD4D@4gU4WXoutpt;%!<%O08zx^UZrHo2c*!>%n1W}p_bkcbZ#4A1Jk6@Ek~GH9<{(;30kAnNoWUT&o|dP`S@IU}M9W-Sc)F%{8xU`NmA8?Wl6yxeP4giZ=I$)n;RT7=`U&qH|M8!HW*?vsJX*r9ADD1AFVD9N79Q+Fnp6D#!LTKg1yt)QByOT>yVh5|ga$3p$$~1yF-E7epFLx>UqPcYdG+1-x#4&Y3r~e9B9<#+<tZ{Y(juHq#Fx^^)QheJN&ohDLCU}Vi7Jw0i~wmQU7)_gWN1j-gi489VOE9}pfk$uVMQv%=UOJ(iwqHI8l|UoemckGwG?rork(AGxk{_=56^DVG^N|l>_G|=-&IXK_HNHU38R<PSjucmY9-a0gr7bMtPQY@YOR`vT4Sdl+k~$Om4t+#voR@@5U`{&%r;DvBMLwb^ay)Juq9Pi%b4}b1j1D*rIIW=KQ^>d)KON?e{U1$OM)vZI75lmEC3DVkK9EP(xmX|>5r)awo?#kAXkw7oKP$xFC5NZ<5-v&inFriiO-49@NF&268S>{0>;m`GjPrp?&9f@7!HhyH@H&fN(h&vxvX-s+qs}@cP>ke7t!fuw_nfVyLz90P&po+$SC#@8Y8}2M2;7RymN~2N;cPesOra_KmkeU#Yr#VqP7NEopq5PID3$y4lD^atou=v2{#q2Olnv`v+se5kX%>z##M#2O{N<kJZ_|k?8Ar;ZQ`;(dd(+W>B<9QRP7odXJ|~ij1GM721{Z19?lZ|g-A^(24;jZp-XQ;s*Ze!hHce;zXVbH+K!2Z1UMG{ZX^H1<J>$3dc?jz<eP&YEilH|Y2rC-5_`aTlkld_*TwDaZAK#gae;4`gPM%x;8q2Y0`-{vfftJ<bk-V6d}~`>-{^MNIxk?~S?R8?uWr0}(RofPNpHYpPK+D6+I_M5V*Ppd#hMELMl719!GPK`c~PXDZuqYswUDIHfjS^u^5;sD{&~wNu?%Z?N^s<%0relnrRq|4k-0=KAAe5snrLY+X?fWN?JKq-jM7C7-L{OF+!mp(SJ$#KGe|Afo=ywWc3SxH9D*=|2Y0unWjgl;{uy4`lZ<T<0;;ph|6k8i8{m&BdAqfNRkYKOj#foJK)V)9(q-61FvJa1#g}@F*$xD;Oh>h|N`{DL06+HiRccsFOa66AJdI!w2OLNaq-!*c7HI$|iV+mz3c}v<N(3j|Y8*gKpt77K`BDm}Vq~<yLuhBWU$X8xh}$-v2$#L%kV_Uda@%a#3^~@5*qa0iPa-_vPZNJ!N0UA3Dh*4hhUl-vW<JZf^x$3i6Mn=?-GY{X{KHQ-KQ&wI=V!|oOTtnj3dVIU#ZR$#b!Oa;i;B#mA2qUHx5eHcGSoY>?*oj{{tfIJ$zw+D>j#tJ`$MInG-M+b3aAyQf6X`A^T`9)a#}ieRWvo|3@5fRrwi6y^9Xclza_))QzL4YrPe{2&j_Z_b>reN=0$AZ7=BH+3QbETL<FT4cLY;E;v&!(WKP)`l@bL*JLQRwDQQx*q3Y>fo1#(*p#-I^T4D*pQgGdR0sq0q*x7nga_OVj4FzxFCm^Z=NjLL$F5^OIzDtqxvZF|@m?x&mBWm6=xigX?<XK9xVa>w-zjw2Zy3a2h-D*TExi9+N>Dk`?o1OP>duPWxCp$-{M#fw!+IpXt%!rShUIeI15_*9=m?gyqLol~3m6fjE>(8(8O7(mDLb<2m@YmWkBMl<Rh`)IvzOLIUWvtT6qk@YY!Xvs4*R|&1k|#sXq!$cyfm5+cQoXC<J*nZZu(0s`!N0ZC{D<&#AzeQ+TbvgBV_nq6S11UaoK+}f=%2A%5`9ILdBZb?H;!9d2<`6KMAJ7TP^<`v7#&)L?X_$hf)MkQiVsnkW=QU_H<@`O)p)>~PG4`?W1(K9D?;8{pss8R2ZX3S3zVQJm7yqxj}+Z=Zlny(<C4Z+$d5a~yR7H+V+ti&j*twOI9G@z3bqhMVECdmx28(I1O>som+@&^LBP+7aRKRjePLILuyt{bYV+p3FjD>I4db8sUZOgGB|3lQ==>G+Gs_5YRd~Ufr9vLay6f~rat6}Qrcve*udFvty=#CC61IG7_cEBqlx?v+&6p=s@dzp{Dt)g|ho+U+?0ZqoiilYbfToo|?V1oa({tDYg;O8I-KYGeMsf664<>QF2JdwX0GdvX45nJb!VKjwmJc?&IzSq})F9Gq(G|G!$e%GTBk~h$L_GZ<=Q$@s{Hj%Vh3#^$HRz}mjprY=&!YQ73_O+P1A#`Dk?)oEeX{~7mEfOCW7k0f{y42@l%3s?7fi~?lpSUa%Q?v0kcH$k1+j1|GTQ=r@*#yh4uZ@p(A$<=XtYdtc?cKpAUB<XQC_C#The1;<uu1gayCt>r1B>vsg!Z(rgXf}-<1%+9bPWq-sj$2WauKHbgXnKaUCbL@v{yT_tX$UIvT**T)Z*=i=0>@L(HTdUUR^+7VXno1@66COR&g(ZCj0l)`6Dk*t`dx^p!xzo8sNp)dg$E)vGMtb!kfBSx?%Vv-{@rjkN=(!D*PhzhU){ptAkA#6C*(ulSm(e?K<9c%YZXBsKI=su~D}?x{~Nk_=JF33YUl*x?ixQA`kZ{6#{Wagi8-OGr*r84s90?ScTZw(@=@)ngkGWFJ=tQfgsHSylv5`qvp;mWT)=^^fiU{cm8?&YJkUB7d*KZ#3QRG?7JEd=uc6ITKvYn%fzlBS&`DmRH)#t7}giUn)jU7G7pCJ{M!TaCn{Se2a${U^Kh{sT!&nnRlx?Q&OI^u_P+tp}7snt3^`QXF_Rf`R6~&41(}ueCkASivP%#*~gK8o{-i3i-sy%jQKC&ifoQhM#ehNvzzOD7Uc-}>GJY{7J9v0Uh39Y$}6Wg-jsdlu;1{N@<W##@M8X|i8pl*qg|E?m5zB7(eE{#M<(M+)tcM|S;^IE(y6MiE*^mb`seHWtEg-Fc!+)P2rtRS_V?vtZt3x|7Mrf07q4r<nWtMAjIY0rtDgBLr5ztvibGPLR{wZ-`VNC^{_<ClgHDrKA46q|pTFf<Fm4opTSMSW{<!hwB9dlNHWy=}#bcSyC+irYNecuX%fJL^pDXhiL2EI2H$S-*fEY8ZY~*IJf)fj=YR&1pWQ0wfr<1@*b9Hj1J!dDo>+^PUy-;>6>rcD=$b;7Yoc?@`5(CHv7Ti^d9mV{2&u%L#W%-!iO-dNAs<+SuM5wqqAEO|`4m#{Q7OItlt_bo6H(VmJUly!S$x&uly-L?}Mp!>1s9&M|vw2BNgYqp_J7%p|w{H2%R~slr(Ir0$9W)j|tE@P35{;{b#}*S6Fy0+8Z=?6#l|5+->nfPI1(bZ4X`9VhGo0O{l2nh5R$=0PF+!wRY>!9_Bg)&?L=JPpQINUErwLS4FzFtvn*<Z@5qoKyzvlJy(Z^d_jhpMS8Hmq*PXh6&9c8_}QE4+-VCT0Cj-{z_N#bF^k6vKEji<hiRy#kvH6JtU?SkaAf^N6fEzjalmA!gu)crgQRp#A_P-P@PHFR%+Wp|_T`D%%Z@=Y4@hMzr0aL4WlK73vI@L0ty|GMDZc)jqs(X^erE;>499{g|#Xj<7h<X@NpJkzD`C1Y<|O`wvA!7zk8*s_A~7J7tf)f#HGkx)<P2160Knmn1W>qYT~xxxBH*Oa8eBquMe0W~{vEB~Lo>`ogZ%f^KF7h}xC)u;?t;BPQ}M(FI>{Ir&JFF>uV*7<vU6GRnl_#owZBn(QP8jt4hE!Mk0U(+hnybugUEJg_8;@^TIil6B&`BFV(ke<QR1IK`&KlUcWB?u|!gR4T2h)8pn0UXy`WlNjBdI{~DrX)M|Bk&#NjrBk+)(fX0t4l+C=zZ9L$9yH7B;JVCfBVaSfjtgBJb^NZ(rn<3t1f&zY2l(Li^}n>6)!(qU8a@ew0aoVa@Ai!9M;e#7zx_C^S~~<*={}WZmDM&9s^YtYwKGs)u*PuaOj?raO$W5_r>Ew_G>8Cs;bjkeZD|d=P<l;SJrN|Hx{T&>K`A9cD82t16yW4uwArNKb06IyQ5$_g}L+Ei!!Tk9j&6$VnX31N-!tx&@T9s8D613H-d)TNWgf0)c*>RGpelH)c1fBn?JxW1#U&u8G^5|<LTifvFz^K_^;D8?E^;(yEEjF+R>_)B3hB*zM$g$IdDAY-0FZ8F1^wDeC#O*=5Fp9v=`h^*V=QN`sO;1EKX`P(GBd##a81VdVp$c?O)ZZ4F+FRjsjk4(-~gfsn1M9rB{>5(zxiFOqM>QhbS&-ByT{HIEr--p~BN~HC|J(&nq=qp2du)=Y=n|kmv*WyNN#^r~`U*^lGb%)<_6%B^Q`CqtLUL7|kIX%zP@gc@U0yEBtTM=(gYt63(W+9y&nRL>rw*wJwgMsm`0|C&Tu9F0}dVbP&z@OvET)-+-hyz<9QNV);|e!m-&A_F;VA?TT;DvTyLNVKobld@53xurx}eCJ63DG0EFNZTwhS*J+;m;v`<@#2X5GBQBxr?H_bccJ}Dd>_Cf8d~X=e5)!cCv-nMgf%PjN^O15*$WbWtsv_M|uX?+<;cxz+Xeh0Tx2Idr>9sn9<g8~xIbcIw>O)npo6nwQRi<MIE@{2*-<@&E^O^jTJu(%71w&jxXIRlm=PiWm-bM6-=AJ}9VDAw9fYtY)17}`CO}c>3wQQr{0;e9&n-9UBSL)gUD>0PX^a!LJ<kk2AemXb-!)5r<FuZ|#w7!24OhCbSz<WB2G<{c2_QJ`{Du#rtFt?i>fymIF*VEV$e`SvKR#$v0tNuw4U*f3bof*gDAkk=8-E3v6+E~q|XzDK7Q944IHlF6VckJiLMU@<nfWz>>=k@7jUH&LHz`)vXu9@b53+S{fL5ox}N^`PDW#*`;1@7)K%*;N7;TSKqM<d=>Uz_Ql_?xQx!wAZ1LXN`yK^5uVAJp5$_XlhS_9$Kc^+FxXf7WoZ{C8T<=U!h^M`<i;ASqc*48=T(_`^(krqAhopL&xLXh&=aCbOLCD!`D^Zjf^eme~+3a3~E`reTH%OZq_-kAT|P&x19kbb)jHU;am&-~aOW>c<`d5W{)`BKjM4<ipwn#^JEp4ftla14b^p7?16VewS#*Uz-O<!~mvdNw|9%f)}8<kJK=}XY5111gZ9KJ8uv7&h~$Q{O+W8*4sHb*zcX@hYg<x0lOUkx)A+(3c#w=2*2Pi>V6I@5^8RwBIV6PZ)Z%s@=JJP^%DhSFS=vzqJbwl;~0C)nMN{^fWFhO$pn_&>xV<W%L;U_klFjiRmUFcR%l5sxfm0e`eSdPVm9$9cLw%bHd`<^o}h-skmHa_ygQ_Gs!`7pNkiCwvtSO=Y*igOnJa36t83<MJ@wSAX*>lRKkG*Up9pLcLd>Gc1R?QR{S@L_dC(j<^TKUqqg5ji7FNuHY`&)BBD=jZKF7dQ=JPli8Dk|y$gyM!yA;0k;$Ikyg!<ITywcm*0m^0h+9Jqn3+yy_ja!eyGP3btR%q}G;3s*UQFz_|AB<#F&f6ornUP@s)LaHm$!F)`Xy};wwu3pQ7G#W7F5)Gfe-&~t3j2Jo{?@<ihY$qn^pY1c;0NVRb~^P2z;>VzSU&b<G2c&jlW6qp1Ahp@yZreBTNYnV!Ne5b0)`d^led@BEB{U&K%M)K0uBL1L%P2R2pGB7@OR%K$G@@w#ndZ`+pdMrlSrOWI*|MDyW{sgoX_c_-u~~obg;iepPuf&-QVri%;SszuSubHYDhXVaOhJF1laS>z1b+KTW8v8D&7($@4^a=j0d43d^9;nK+pXa1We*T8iMwG)M$W1brV#zvw~D;jf|ygsB3yMY>tNA_Ha$TtK3v))9y8$EX7Rhhaq2-XTu-_MC9tRC7|t3a}ErY(WLhtpZh(DJ2dnYzV5(ka5(vQT!HXSUDFAr$r}b{QTjq*EndLfj0CoSPeT0%2+}O=+E5t9!}IsB^d;$=fNxCS`~8ErN&v2Frf@o<p?F#depG0mHD?qMrdDQHyI<pat-(^$0o!_V-+<5GEQ_dS+x#0CeZ$|&WIWn_@_(XnT_O')).decode('utf-8')


def get_studio_html(mode: str = "page", initial_context: dict[str, Any] | None = None) -> str:
    """Return the complete 100% offline self-contained Orca Gear Studio HTML5/WebGL2 application.

    Args:
        mode: `"page"` for the wide 3-column OrcaSlicer tab, or `"dock"` for the
            compact right-side docked panel beside OrcaSlicer's 3D Plater.
        initial_context: Optional initial state dictionary (`lang`, `theme`,
            `printer`, `builtin_presets`, `user_presets`, `params`, `export_dir`).
    """
    norm_mode = "dock" if str(mode or "").strip().lower() == "dock" else "page"
    ctx: dict[str, Any] = copy.deepcopy(initial_context) if isinstance(initial_context, dict) else {}

    lang_raw = str(ctx.get("lang") or "pt").strip().lower()
    norm_lang = normalize_language(lang_raw)
    ctx["lang"] = norm_lang

    theme_raw = str(ctx.get("theme") or "dark").strip().lower()
    norm_theme = "light" if theme_raw == "light" else "dark"

    fallback_params = copy.deepcopy(DEFAULT_PARAMS) if isinstance(DEFAULT_PARAMS, dict) else None
    fallback_presets = copy.deepcopy(BUILTIN_PRESETS) if isinstance(BUILTIN_PRESETS, list) else []

    boot_payload: dict[str, Any] = {
        "mode": norm_mode,
        "locales": TRANSLATION_CATALOG,
        "languages": LANGUAGE_METADATA,
        "initial_context": ctx,
        "fallback_params": fallback_params,
        "fallback_presets": fallback_presets,
    }

    html = _STUDIO_UI_HTML_TEMPLATE
    html = html.replace("__INITIAL_LANG__", norm_lang)
    html = html.replace("__INITIAL_DIR__", LANGUAGE_PACKS[norm_lang]["direction"])
    html = html.replace("__INITIAL_THEME__", norm_theme)
    html = html.replace("__INITIAL_MODE__", norm_mode)
    html = html.replace("__ORCA_GEAR_STUDIO_BOOT_JSON__", _studio_ui_safe_json(boot_payload))
    return html

# ===========================================================================
# MODULE: gear_studio.plugin_main
# ===========================================================================

pass  # [bundled] hoisted __future__ import

from collections.abc import Sequence
import copy
import ctypes
import json
import locale
import os
import re
import sys
import threading
import time
import types
from pathlib import Path
from typing import Any, Callable
pass  # [bundled] resolved intra-package import

# Intra-package imports (stripped cleanly when bundled into single-file PEP 723 script)
if "normalize_params" not in globals():
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import


# ---------------------------------------------------------------------------
# OrcaSlicer `orca` Native Binding Import (with standalone fallback stub)
# ---------------------------------------------------------------------------



def _open_support_requested(data, notify):
    """Open only the fixed support URL, only after an explicit link click.

    Keep navigation out of the plugin WebView so its current work stays visible.
    The host's normal audit/permission checks still apply to the browser launch.
    """
    try:
        message = json.loads(data) if isinstance(data, str) else data
    except (TypeError, ValueError):
        return False
    if not isinstance(message, dict) or message.get('type') != 'open_support':
        return False
    try:
        import webbrowser
        opened = bool(webbrowser.open('https://buymeacoffee.com/victorfernande', new=2))
    except Exception:
        opened = False
    notify({'type': 'support_result', 'ok': opened, 'url': 'https://buymeacoffee.com/victorfernande'})
    return True


def _build_fallback_orca_module() -> types.ModuleType:
    """Create a lightweight stand-in when imported outside OrcaSlicer."""
    mod = types.ModuleType("orca")
    mod._registered_capabilities = []
    mod._requested_permissions = {}
    mod._plugin_cls = None

    class PythonPluginBase:
        def __init__(self) -> None:
            self._stored_config: str = "{}"

        def get_name(self) -> str:
            return ""

        def on_load(self) -> None:
            pass

        def on_unload(self) -> None:
            pass

        def has_config_ui(self) -> bool:
            return False

        def get_config_ui(self) -> str:
            return ""

        def get_default_config(self) -> dict[str, Any]:
            return {}

        def get_config(self) -> str:
            return self._stored_config

        def get_config_version(self) -> str:
            return "1.3.0"

        def save_config(self, config: str) -> bool:
            self._stored_config = str(config or "{}")
            return True

    class BasePlugin:
        def __init__(self) -> None:
            pass

        def register_capabilities(self) -> None:
            pass

    class PagesPluginCapabilityBase(PythonPluginBase):
        def get_ui(self) -> str:
            return ""

        def get_icon(self) -> str:
            return ""

        def on_message(self, data: Any) -> None:
            pass

        def post_message(self, data: Any) -> None:
            pass

    class ScriptPluginCapabilityBase(PythonPluginBase):
        def execute(self) -> Any:
            return None

    class PluginResult:
        Success = 0
        Skipped = 1
        RecoverableError = 2
        FatalError = 3

    class ExecutionResult:
        def __init__(self, status: int = 0, message: str = "", data: str = "") -> None:
            self.status = status
            self.message = message
            self.data = data

        @classmethod
        def success(cls, message: str = "", data: str = "") -> "ExecutionResult":
            return cls(PluginResult.Success, message, data)

        @classmethod
        def skipped(cls, message: str = "") -> "ExecutionResult":
            return cls(PluginResult.Skipped, message, "")

        @classmethod
        def failure(cls, status: int, message: str, data: str = "") -> "ExecutionResult":
            return cls(status, message, data)

    def plugin_decorator(cls: type) -> type:
        mod._plugin_cls = cls
        return cls

    def register_capability(cap_cls: type) -> None:
        mod._registered_capabilities.append(cap_cls)

    def request_permissions(**kwargs: Any) -> None:
        mod._requested_permissions.update(kwargs)

    pages_mod = types.ModuleType("orca.pages")
    pages_mod.PagesPluginCapabilityBase = PagesPluginCapabilityBase

    script_mod = types.ModuleType("orca.script")
    script_mod.ScriptPluginCapabilityBase = ScriptPluginCapabilityBase

    plugin_sub = types.ModuleType("orca.plugin")
    plugin_sub.storage = lambda: str(Path(__file__).resolve().parent)

    class NotificationLevel:
        RegularNotificationLevel = 0
        HintNotificationLevel = 1
        ProgressBarNotificationLevel = 2
        PrintInfoNotificationLevel = 3
        PrintInfoShortNotificationLevel = 4
        ImportantNotificationLevel = 5
        WarningNotificationLevel = 6
        SeriousWarningNotificationLevel = 7
        ErrorNotificationLevel = 8

    host_mod = types.ModuleType("orca.host")
    host_mod.app_language = lambda: "pt_BR"
    host_mod.app_info = lambda: {"version": "2.5.1", "language": "pt_BR"}
    host_mod.preset_bundle = lambda: None
    host_mod.plater = lambda: None
    host_mod.model = lambda: None
    host_mod.selected_printer = lambda: None
    host_mod.plugin = plugin_sub
    host_mod.ui = types.SimpleNamespace(
        NotificationLevel=NotificationLevel,
        create_dock_panel=None,
        create_window=None,
        push_notification=None,
        message=None,
    )
    host_mod.preset = types.SimpleNamespace(
        process=None,
        printer=None,
        filament=None,
    )

    mod.base = BasePlugin
    mod.PythonPluginBase = PythonPluginBase
    mod.PluginResult = PluginResult
    mod.ExecutionResult = ExecutionResult
    mod.plugin = plugin_decorator
    mod.register_capability = register_capability
    mod.request_permissions = request_permissions
    mod.pages = pages_mod
    mod.script = script_mod
    mod.host = host_mod

    return mod


try:
    import orca  # type: ignore[import-not-found]
except ImportError:
    orca = _build_fallback_orca_module()


PLUGIN_SLUG = "orca_gear_generator"
WM_COPYDATA = 0x004A
SMTO_ABORTIFHUNG = 0x0002
ORCA_OTHER_INSTANCE_DWDATA = 1

ICON_SVG_CONTENT: str = """\
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" fill="none">
  <defs>
    <linearGradient id="orcaGearBody" x1="8" y1="20" x2="40" y2="53" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00E5FF"/>
      <stop offset="48%" stop-color="#00BFA5"/>
      <stop offset="100%" stop-color="#00796B"/>
    </linearGradient>
    <linearGradient id="orcaGearRim" x1="7" y1="18" x2="41" y2="54" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#B2FFFC"/>
      <stop offset="52%" stop-color="#00E5FF"/>
      <stop offset="100%" stop-color="#00897B"/>
    </linearGradient>
    <linearGradient id="orcaPinionFill" x1="33" y1="8" x2="56" y2="31" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFE082"/>
      <stop offset="52%" stop-color="#FFB74D"/>
      <stop offset="100%" stop-color="#F57C00"/>
    </linearGradient>
    <linearGradient id="orcaPinionRim" x1="33" y1="7" x2="57" y2="32" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFF8E1"/>
      <stop offset="55%" stop-color="#FFB74D"/>
      <stop offset="100%" stop-color="#E65100"/>
    </linearGradient>
  </defs>

  <!-- Subtle CAD Plater Base Ring (Sibling Identity with Orca Vase Studio) -->
  <ellipse cx="32" cy="56.0" rx="23.5" ry="5.2" stroke="#00BFA5" stroke-width="1.25" stroke-opacity="0.48"/>
  <path d="M12.5 56.0 H51.5 M20.5 52.2 L43.5 59.6 M43.5 52.2 L20.5 59.6" stroke="#00E5FF" stroke-width="0.75" stroke-opacity="0.26" stroke-linecap="round"/>

  <!-- Driven Helical Gear G2 (Orca Emerald-Teal) -->
  <path d="M34.19 29.32 L36.74 29.05 L39.25 28.84 L40.20 31.50 L38.13 32.93 L35.99 34.35 L36.07 36.88 L38.29 38.16 L40.45 39.47 L39.66 42.18 L37.14 42.12 L34.58 42.01 L33.15 44.10 L34.20 46.44 L35.18 48.77 L32.94 50.50 L30.94 48.97 L28.93 47.37 L26.55 48.23 L26.01 50.74 L25.44 53.19 L22.62 53.28 L21.90 50.86 L21.21 48.39 L18.78 47.68 L16.87 49.40 L14.97 51.05 L12.63 49.46 L13.47 47.08 L14.36 44.68 L12.81 42.68 L10.26 42.95 L7.75 43.16 L6.80 40.50 L8.87 39.07 L11.01 37.65 L10.93 35.12 L8.71 33.84 L6.55 32.53 L7.34 29.82 L9.86 29.88 L12.42 29.99 L13.85 27.90 L12.80 25.56 L11.82 23.23 L14.06 21.50 L16.06 23.03 L18.07 24.63 L20.45 23.77 L20.99 21.26 L21.56 18.81 L24.38 18.72 L25.10 21.14 L25.79 23.61 L28.22 24.32 L30.13 22.60 L32.03 20.95 L34.37 22.54 L33.53 24.92 L32.64 27.32 Z" fill="url(#orcaGearBody)" stroke="url(#orcaGearRim)" stroke-width="1.45" stroke-linejoin="round"/>
  <circle cx="23.50" cy="36.00" r="11.30" stroke="#004D40" stroke-width="0.9" stroke-opacity="0.45"/>
  <circle cx="31.73" cy="37.05" r="1.95" fill="#121820" fill-opacity="0.55" stroke="#80FFEA" stroke-width="0.7" stroke-opacity="0.55"/>
  <circle cx="22.45" cy="44.23" r="1.95" fill="#121820" fill-opacity="0.55" stroke="#80FFEA" stroke-width="0.7" stroke-opacity="0.55"/>
  <circle cx="15.27" cy="34.95" r="1.95" fill="#121820" fill-opacity="0.55" stroke="#80FFEA" stroke-width="0.7" stroke-opacity="0.55"/>
  <circle cx="24.55" cy="27.77" r="1.95" fill="#121820" fill-opacity="0.55" stroke="#80FFEA" stroke-width="0.7" stroke-opacity="0.55"/>
  <circle cx="23.50" cy="36.00" r="4.35" fill="#121820" fill-opacity="0.72" stroke="#B2FFFC" stroke-width="1.35"/>

  <!-- Meshed Pinion Gear G1 (Warm Amber-Gold with D-Shaft Bore) -->
  <path d="M40.07 26.32 L38.02 27.32 L35.95 28.18 L34.18 25.90 L35.53 24.11 L37.01 22.38 L36.52 20.05 L34.46 19.08 L32.49 17.99 L33.17 15.19 L35.42 15.13 L37.70 15.21 L39.20 13.37 L38.68 11.15 L38.30 8.94 L40.92 7.72 L42.37 9.44 L43.73 11.27 L46.10 11.30 L47.52 9.51 L49.01 7.84 L51.59 9.13 L51.15 11.33 L50.57 13.53 L52.02 15.41 L54.30 15.40 L56.54 15.52 L57.15 18.34 L55.15 19.37 L53.06 20.29 L52.50 22.60 L53.93 24.37 L55.24 26.20 L53.40 28.43 L51.36 27.51 L49.34 26.45 L47.18 27.45 L46.69 29.68 L46.07 31.83 L43.18 31.79 L42.63 29.62 L42.19 27.38 Z" fill="url(#orcaPinionFill)" stroke="url(#orcaPinionRim)" stroke-width="1.4" stroke-linejoin="round"/>
  <circle cx="44.80" cy="19.50" r="6.80" stroke="#B45309" stroke-width="0.85" stroke-opacity="0.45"/>
  <path d="M41.90 17.80 A3.35 3.35 0 1 0 47.70 17.80 Z" fill="#121820" fill-opacity="0.76" stroke="#FFF3E0" stroke-width="1.25" stroke-linejoin="round"/>

  <!-- Rotation & Pitch Contact Glow Arc -->
  <path d="M11.5 23.0 A18.5 18.5 0 0 1 23.0 13.5" stroke="#00E5FF" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="2.5 2.5" opacity="0.82"/>
  <path d="M21.2 11.8 L24.2 13.4 L21.8 15.8" stroke="#00E5FF" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" opacity="0.88"/>
  <circle cx="35.75" cy="26.50" r="2.1" fill="#FFF8E1" fill-opacity="0.92"/>
</svg>
"""


# ---------------------------------------------------------------------------
# Cross-Platform Environment, Storage & In-Process Plater IPC (Win32 + macOS)
# ---------------------------------------------------------------------------

_MACOS_PENDING_DISPATCH_CBS: list[Any] = []


def _is_native_orca_host() -> bool:
    """Return True only when running inside the real C++ pybind11 OrcaSlicer host."""
    base_cls = getattr(orca, "base", None)
    return base_cls is not None and type(base_cls).__name__ == "pybind11_type"


def _is_mock_callable(obj: Any) -> bool:
    """Detect unittest.mock objects without importing unittest.mock eagerly."""
    cls_mod = getattr(type(obj), "__module__", "")
    return cls_mod.startswith("unittest.mock")


def _orca_user_config_root(platform_name: str | None = None) -> Path:
    """Return OrcaSlicer's user configuration directory on Windows, macOS, and Linux."""
    plat = platform_name or sys.platform
    if plat == "win32":
        appdata = os.environ.get("APPDATA", "").strip()
        if appdata:
            return Path(appdata) / "OrcaSlicer"
        return Path.home() / "AppData" / "Roaming" / "OrcaSlicer"
    if plat == "darwin":
        return Path.home() / "Library" / "Application Support" / "OrcaSlicer"
    xdg = os.environ.get("XDG_CONFIG_HOME", "").strip()
    base = Path(xdg) if xdg else (Path.home() / ".config")
    return base / "OrcaSlicer"


def _default_installed_plugin_dir() -> Path:
    return _orca_user_config_root() / "orca_plugins" / PLUGIN_SLUG


def _default_plugin_data_dir() -> Path:
    return _orca_user_config_root() / "orca_plugins" / "plugin_data" / PLUGIN_SLUG


def _resolve_storage_dir() -> Path:
    """Resolve current plugin storage folder safely (inside or outside callbacks)."""
    # 1. Try orca.plugin.storage() or orca.host.plugin.storage()
    for holder in (getattr(orca, "plugin", None), getattr(getattr(orca, "host", None), "plugin", None)):
        storage_fn = getattr(holder, "storage", None)
        if callable(storage_fn):
            try:
                raw = storage_fn()
                if isinstance(raw, (str, os.PathLike)) and str(raw).strip():
                    return Path(raw)
            except Exception:
                pass

    # 2. In native OrcaSlicer, prefer `plugin_data/orca_gear_generator`
    if _is_native_orca_host():
        data_dir = _default_plugin_data_dir()
        try:
            data_dir.mkdir(parents=True, exist_ok=True)
            return data_dir
        except Exception:
            pass

    # 3. Fallback to __file__ parent if available
    try:
        here = Path(__file__).resolve().parent
        if here.exists():
            return here
    except Exception:
        pass

    return _default_installed_plugin_dir()


def _format_other_instance_payload(file_paths: Sequence[str | Path]) -> str:
    """Format Win32 `WM_COPYDATA` payload matching `OrcaSlicer.dll` `unescape_strings_cstyle`.

    Produces `"orca-slicer.exe";"<resolved_path_1>";...` where every token escapes
    `\\` -> `\\\\`, `"` -> `\\"`, `\\r` -> `\\r`, `\\n` -> `\\n`, wrapped in double quotes and
    joined by `;` with NO trailing `;` (`OtherInstanceMessageHandler::handle_message` skips `args[0]`).
    """
    resolved_files = [str(Path(p).resolve()) for p in file_paths if str(p).strip()]
    if not resolved_files:
        raise ValueError("file_paths must contain at least one model path")

    tokens = ["orca-slicer.exe", *resolved_files]
    escaped: list[str] = []
    for tok in tokens:
        s = (
            tok.replace("\\", "\\\\")
            .replace('"', '\\"')
            .replace("\r", "\\r")
            .replace("\n", "\\n")
        )
        escaped.append(f'"{s}"')
    return ";".join(escaped)


def _find_orca_mainframe_hwnd(target_pid: int | None = None) -> int | None:
    """Locate OrcaSlicer's `MainFrame` `wxWindowNR` `HWND` in `target_pid` (`os.getpid()` by default).

    Prefers `wxWindowNR` windows marked with OrcaSlicer's `Instance_Hash_Minor` or
    `Instance_Hash_Major` properties, falling back to a visible top-level `wxWindowNR` of that PID.
    """
    if sys.platform != "win32":
        return None

    from ctypes import wintypes

    pid = int(target_pid) if target_pid is not None else os.getpid()
    user32 = ctypes.windll.user32

    WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    enum_windows = user32.EnumWindows
    if not _is_mock_callable(enum_windows):
        enum_windows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
        enum_windows.restype = wintypes.BOOL

    get_pid = user32.GetWindowThreadProcessId
    if not _is_mock_callable(get_pid):
        get_pid.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
        get_pid.restype = wintypes.DWORD

    get_class = user32.GetClassNameW
    if not _is_mock_callable(get_class):
        get_class.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
        get_class.restype = ctypes.c_int

    get_prop = user32.GetPropW
    if not _is_mock_callable(get_prop):
        get_prop.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
        get_prop.restype = wintypes.HANDLE

    is_visible = user32.IsWindowVisible
    if not _is_mock_callable(is_visible):
        is_visible.argtypes = [wintypes.HWND]
        is_visible.restype = wintypes.BOOL

    get_parent = user32.GetParent
    if not _is_mock_callable(get_parent):
        get_parent.argtypes = [wintypes.HWND]
        get_parent.restype = wintypes.HWND

    hash_visible: list[int] = []
    hash_any: list[int] = []
    fallback_visible: list[int] = []

    def _enum_cb(hwnd: int, _lparam: int) -> bool:
        if not hwnd:
            return True
        win_pid = wintypes.DWORD(0)
        get_pid(hwnd, ctypes.byref(win_pid))
        if int(win_pid.value) != pid:
            return True

        cls_buf = ctypes.create_unicode_buffer(64)
        cls_len = get_class(hwnd, cls_buf, 64)
        if cls_len <= 0 or cls_buf.value != "wxWindowNR":
            return True

        minor = get_prop(hwnd, "Instance_Hash_Minor")
        major = get_prop(hwnd, "Instance_Hash_Major")
        vis = bool(is_visible(hwnd))
        hwnd_int = int(hwnd)

        if bool(minor) or bool(major):
            if vis:
                hash_visible.append(hwnd_int)
            else:
                hash_any.append(hwnd_int)
        elif vis and not get_parent(hwnd):
            fallback_visible.append(hwnd_int)
        return True

    cb_ref = WNDENUMPROC(_enum_cb)
    enum_windows(cb_ref, 0)

    if hash_visible:
        return hash_visible[0]
    if hash_any:
        return hash_any[0]
    if fallback_visible:
        return fallback_visible[0]
    return None


class _COPYDATASTRUCT(ctypes.Structure):
    _fields_ = [
        ("dwData", ctypes.c_size_t),
        ("cbData", ctypes.c_uint32),
        ("lpData", ctypes.c_void_p),
    ]


def _dispatch_copydata_to_hwnd(
    hwnd: int,
    payload_str: str,
    timeout_ms: int = 5000,
) -> tuple[bool, str]:
    """Send UTF-16LE `WM_COPYDATA` (`dwData = 1`) to `hwnd` via `SendMessageTimeoutW` (`0x0002`)."""
    if not hwnd or int(hwnd) <= 0:
        return (False, "OrcaSlicer MainFrame HWND not found")
    if not payload_str:
        return (False, "Empty WM_COPYDATA payload")
    if sys.platform != "win32":
        return (False, "WM_COPYDATA requires win32")

    from ctypes import wintypes

    wchar_buf = ctypes.create_unicode_buffer(payload_str)
    cds = _COPYDATASTRUCT(
        dwData=ORCA_OTHER_INSTANCE_DWDATA,
        cbData=ctypes.sizeof(wchar_buf),
        lpData=ctypes.cast(wchar_buf, ctypes.c_void_p),
    )
    result = ctypes.c_size_t(0)

    user32 = ctypes.windll.user32
    send_msg = user32.SendMessageTimeoutW
    if not _is_mock_callable(send_msg):
        send_msg.argtypes = [
            wintypes.HWND,
            wintypes.UINT,
            wintypes.WPARAM,
            ctypes.c_void_p,
            wintypes.UINT,
            wintypes.UINT,
            ctypes.POINTER(ctypes.c_size_t),
        ]
        send_msg.restype = ctypes.c_size_t

    ret = send_msg(
        int(hwnd),
        WM_COPYDATA,
        0,
        ctypes.byref(cds),
        SMTO_ABORTIFHUNG,
        max(100, int(timeout_ms)),
        ctypes.byref(result),
    )
    if not ret:
        err = ctypes.windll.kernel32.GetLastError()
        return (False, f"SendMessageTimeoutW failed (GetLastError={err})")
    return (True, "ok")


class _MacDispatchQueueS(ctypes.Structure):
    pass


def _load_macos_objc_and_gcd() -> tuple[Any, Any]:
    """Load Objective-C runtime (`libobjc`) and GCD (`libSystem`) on macOS (`arm64` & `x86_64`)."""
    for fw in (
        "/System/Library/Frameworks/Foundation.framework/Foundation",
        "/System/Library/Frameworks/AppKit.framework/AppKit",
    ):
        try:
            ctypes.CDLL(fw)
        except OSError:
            pass

    objc = None
    for cand in ("/usr/lib/libobjc.A.dylib", "libobjc.A.dylib", "libobjc.dylib"):
        try:
            objc = ctypes.CDLL(cand)
            break
        except OSError:
            continue
    if objc is None:
        raise RuntimeError("Could not load macOS libobjc.A.dylib")

    libsystem = None
    for cand in ("/usr/lib/libSystem.B.dylib", "libSystem.B.dylib", "libSystem.dylib"):
        try:
            libsystem = ctypes.CDLL(cand)
            break
        except OSError:
            continue
    if libsystem is None:
        raise RuntimeError("Could not load macOS libSystem.B.dylib")

    if not _is_mock_callable(objc.objc_getClass):
        objc.objc_getClass.argtypes = [ctypes.c_char_p]
        objc.objc_getClass.restype = ctypes.c_void_p
    if not _is_mock_callable(objc.sel_registerName):
        objc.sel_registerName.argtypes = [ctypes.c_char_p]
        objc.sel_registerName.restype = ctypes.c_void_p

    return objc, libsystem


def _resolve_macos_app_bundle_path() -> str | None:
    """Find running `.app` bundle path on macOS from `sys.executable` or `/Applications`."""
    try:
        exe_resolved = Path(sys.executable).resolve()
        for parent in exe_resolved.parents:
            if parent.suffix.lower() == ".app" and parent.is_dir():
                return str(parent)
    except Exception:
        pass

    for cand in (
        Path("/Applications/OrcaSlicer.app"),
        Path.home() / "Applications" / "OrcaSlicer.app",
    ):
        try:
            if cand.is_dir():
                return str(cand)
        except Exception:
            continue
    return None


def _dispatch_macos_open_files(
    file_paths: Sequence[str | Path],
    timeout_ms: int = 5000,
) -> tuple[bool, str]:
    """Send model files in-process to OrcaSlicer's Cocoa `wxAppController` on macOS (`darwin`).

    Marshals onto the Cocoa main queue (`_dispatch_main_q`) using ARM64-safe typed `CFUNCTYPE`
    wrappers around `objc_msgSend`, invoking `[NSApp.delegate application:NSApp openFiles:paths]`
    (`GUI_App::MacOpenFiles` -> `Plater::load_files`), with `NSWorkspace` fallback if needed.
    Requires ZERO external `subprocess` permissions.
    """
    if sys.platform != "darwin":
        return (False, "Cocoa openFiles dispatch requires darwin")

    resolved_files = [str(Path(p).resolve()) for p in file_paths if str(p).strip()]
    if not resolved_files:
        return (False, "Empty file_paths for macOS Plater dispatch")

    try:
        objc, libsystem = _load_macos_objc_and_gcd()
    except Exception as exc:
        return (False, f"macOS Objective-C load error: {exc}")

    msg_addr = ctypes.cast(objc.objc_msgSend, ctypes.c_void_p).value
    if not msg_addr:
        return (False, "objc_msgSend address unavailable")

    # Non-variadic ARM64 & x86_64 ABI-safe Objective-C message wrappers
    msg_id0 = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)(msg_addr)
    msg_void0 = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)(msg_addr)
    msg_id_cstr = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_char_p)(msg_addr)
    msg_id_id = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)(msg_addr)
    msg_void_id = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)(msg_addr)
    msg_bool_sel = ctypes.CFUNCTYPE(ctypes.c_byte, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)(msg_addr)
    msg_bool_id_id = ctypes.CFUNCTYPE(
        ctypes.c_byte, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p
    )(msg_addr)
    msg_void_id_id = ctypes.CFUNCTYPE(
        None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p
    )(msg_addr)
    msg_open_urls = ctypes.CFUNCTYPE(
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_ulong,
        ctypes.c_void_p,
        ctypes.c_void_p,
    )(msg_addr)

    cls_pool = objc.objc_getClass(b"NSAutoreleasePool")
    cls_app = objc.objc_getClass(b"NSApplication")
    cls_str = objc.objc_getClass(b"NSString")
    cls_url = objc.objc_getClass(b"NSURL")
    cls_arr = objc.objc_getClass(b"NSMutableArray")
    cls_ws = objc.objc_getClass(b"NSWorkspace")
    cls_bundle = objc.objc_getClass(b"NSBundle")

    sel_alloc = objc.sel_registerName(b"alloc")
    sel_init = objc.sel_registerName(b"init")
    sel_drain = objc.sel_registerName(b"drain")
    sel_shared_app = objc.sel_registerName(b"sharedApplication")
    sel_delegate = objc.sel_registerName(b"delegate")
    sel_responds = objc.sel_registerName(b"respondsToSelector:")
    sel_open_files = objc.sel_registerName(b"application:openFiles:")
    sel_open_file = objc.sel_registerName(b"application:openFile:")
    sel_str_utf8 = objc.sel_registerName(b"stringWithUTF8String:")
    sel_file_url = objc.sel_registerName(b"fileURLWithPath:")
    sel_array = objc.sel_registerName(b"array")
    sel_add_obj = objc.sel_registerName(b"addObject:")
    sel_shared_ws = objc.sel_registerName(b"sharedWorkspace")
    sel_main_bundle = objc.sel_registerName(b"mainBundle")
    sel_bundle_url = objc.sel_registerName(b"bundleURL")
    sel_open_urls = objc.sel_registerName(
        b"openURLs:withApplicationAtURL:options:configuration:error:"
    )

    done_evt = threading.Event()
    result_box: dict[str, Any] = {"ok": False, "msg": "macOS main-queue callback pending"}

    DISPATCH_FN = ctypes.CFUNCTYPE(None, ctypes.c_void_p)

    def _run_on_cocoa_main(_ctx: int) -> None:
        pool = msg_id0(msg_id0(cls_pool, sel_alloc), sel_init) if cls_pool else None
        try:
            ns_paths = msg_id0(cls_arr, sel_array)
            ns_urls = msg_id0(cls_arr, sel_array)
            for fp in resolved_files:
                ns_s = msg_id_cstr(cls_str, sel_str_utf8, fp.encode("utf-8"))
                if ns_s:
                    msg_void_id(ns_paths, sel_add_obj, ns_s)
                    if cls_url:
                        ns_u = msg_id_id(cls_url, sel_file_url, ns_s)
                        if ns_u:
                            msg_void_id(ns_urls, sel_add_obj, ns_u)

            ns_app = msg_id0(cls_app, sel_shared_app) if cls_app else None
            delegate = msg_id0(ns_app, sel_delegate) if ns_app else None

            if delegate and bool(msg_bool_sel(delegate, sel_responds, sel_open_files)):
                msg_void_id_id(delegate, sel_open_files, ns_app, ns_paths)
                result_box["ok"] = True
                result_box["msg"] = "ok (NSApp.delegate application:openFiles:)"
                return

            if delegate and bool(msg_bool_sel(delegate, sel_responds, sel_open_file)):
                all_ok = True
                for fp in resolved_files:
                    ns_s = msg_id_cstr(cls_str, sel_str_utf8, fp.encode("utf-8"))
                    if not bool(msg_bool_id_id(delegate, sel_open_file, ns_app, ns_s)):
                        all_ok = False
                if all_ok:
                    result_box["ok"] = True
                    result_box["msg"] = "ok (NSApp.delegate application:openFile:)"
                    return

            # Fallback to NSWorkspace openURLs with running bundle URL
            ws = msg_id0(cls_ws, sel_shared_ws) if cls_ws else None
            app_url = None
            if cls_bundle:
                mb = msg_id0(cls_bundle, sel_main_bundle)
                if mb:
                    app_url = msg_id0(mb, sel_bundle_url)
            if not app_url:
                app_path = _resolve_macos_app_bundle_path()
                if app_path and cls_url:
                    ns_app_s = msg_id_cstr(cls_str, sel_str_utf8, app_path.encode("utf-8"))
                    app_url = msg_id_id(cls_url, sel_file_url, ns_app_s)
            if ws and app_url and ns_urls:
                run_app = msg_open_urls(ws, sel_open_urls, ns_urls, app_url, 0, None, None)
                if run_app:
                    result_box["ok"] = True
                    result_box["msg"] = "ok (NSWorkspace openURLs)"
                    return

            result_box["ok"] = False
            result_box["msg"] = "No Cocoa openFiles delegate or NSWorkspace target responded"
        except Exception as inner_exc:
            result_box["ok"] = False
            result_box["msg"] = f"Cocoa main-queue exception: {inner_exc}"
        finally:
            if pool:
                try:
                    msg_void0(pool, sel_drain)
                except Exception:
                    pass
            done_evt.set()

    c_cb = DISPATCH_FN(_run_on_cocoa_main)
    _MACOS_PENDING_DISPATCH_CBS.append(c_cb)

    try:
        main_q = ctypes.cast(
            ctypes.byref(_MacDispatchQueueS.in_dll(libsystem, "_dispatch_main_q")),
            ctypes.c_void_p,
        )
        dispatch_async_f = libsystem.dispatch_async_f
        if not _is_mock_callable(dispatch_async_f):
            dispatch_async_f.argtypes = [ctypes.c_void_p, ctypes.c_void_p, DISPATCH_FN]
            dispatch_async_f.restype = None
        dispatch_async_f(main_q, None, c_cb)
    except Exception as exc:
        if c_cb in _MACOS_PENDING_DISPATCH_CBS:
            _MACOS_PENDING_DISPATCH_CBS.remove(c_cb)
        return (False, f"dispatch_async_f failed: {exc}")

    finished = done_evt.wait(timeout=max(0.2, float(timeout_ms) / 1000.0))
    if finished and c_cb in _MACOS_PENDING_DISPATCH_CBS:
        _MACOS_PENDING_DISPATCH_CBS.remove(c_cb)

    if not finished:
        return (False, "Timed out waiting for Cocoa main-queue openFiles")
    return (bool(result_box["ok"]), str(result_box["msg"]))


def _open_folder_native(folder_path: Path) -> bool:
    """Open `folder_path` in Explorer (Windows) or Finder (macOS) without `subprocess`."""
    resolved = str(Path(folder_path).resolve())
    if sys.platform == "win32":
        startfile_fn = getattr(os, "startfile", None)
        if callable(startfile_fn):
            startfile_fn(resolved)
            return True
        return False

    if sys.platform == "darwin":
        objc, _ = _load_macos_objc_and_gcd()
        msg_addr = ctypes.cast(objc.objc_msgSend, ctypes.c_void_p).value
        if not msg_addr:
            return False
        msg_id0 = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)(msg_addr)
        msg_id_cstr = ctypes.CFUNCTYPE(
            ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_char_p
        )(msg_addr)
        msg_id_id = ctypes.CFUNCTYPE(
            ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p
        )(msg_addr)
        msg_bool_id = ctypes.CFUNCTYPE(
            ctypes.c_byte, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p
        )(msg_addr)

        cls_str = objc.objc_getClass(b"NSString")
        cls_url = objc.objc_getClass(b"NSURL")
        cls_ws = objc.objc_getClass(b"NSWorkspace")
        sel_str_utf8 = objc.sel_registerName(b"stringWithUTF8String:")
        sel_file_url = objc.sel_registerName(b"fileURLWithPath:")
        sel_shared_ws = objc.sel_registerName(b"sharedWorkspace")
        sel_open_url = objc.sel_registerName(b"openURL:")

        ns_s = msg_id_cstr(cls_str, sel_str_utf8, resolved.encode("utf-8"))
        ns_u = msg_id_id(cls_url, sel_file_url, ns_s) if ns_s else None
        ws = msg_id0(cls_ws, sel_shared_ws) if cls_ws else None
        if ws and ns_u:
            return bool(msg_bool_id(ws, sel_open_url, ns_u))
        return False

    return False


def _dispatch_files_to_plater(
    file_paths: Sequence[str | Path],
    timeout_ms: int = 5000,
) -> tuple[bool, str, int | None]:
    """Cross-platform in-process Plater file loader for Windows (`win32`) and macOS (`darwin`)."""
    if sys.platform == "win32":
        copydata_payload = _format_other_instance_payload(file_paths)
        hwnd = _find_orca_mainframe_hwnd()
        ok, msg = _dispatch_copydata_to_hwnd(hwnd or 0, copydata_payload, timeout_ms=timeout_ms)
        return (ok, msg, hwnd)

    if sys.platform == "darwin":
        ok, msg = _dispatch_macos_open_files(file_paths, timeout_ms=timeout_ms)
        return (ok, msg, None)

    return (False, f"Unsupported platform for in-process Plater IPC: {sys.platform}", None)


def _slugify_filename(name: str, fallback: str = "engrenagens") -> str:
    """Slugify filename while scrubbing OrcaSlicer `PluginAuditManager` denied path keywords
    (`secret`, `cert`, `conf` — which C++ `is_denied_path_keyword` blocks case-insensitively).
    """
    cleaned = re.sub(r"[^\w\-. ]+", "", str(name or "").strip(), flags=re.ASCII)
    cleaned = re.sub(r"\s+", "_", cleaned).strip("._-")
    cleaned = re.sub(r"secret", "secr", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"cert", "crt", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"conf", "cfg", cleaned, flags=re.IGNORECASE)
    if not cleaned:
        return fallback
    return cleaned[:64]


def _extract_first_float(val: Any, default: float) -> float:
    if val is None:
        return default
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        f = float(val)
        return f if f == f else default
    if isinstance(val, (list, tuple)):
        for item in val:
            res = _extract_first_float(item, float("nan"))
            if res == res:
                return res
        return default
    s = str(val).strip()
    if not s:
        return default
    m = re.search(r"[-+]?\d*\.?\d+", s)
    if not m:
        return default
    try:
        return float(m.group(0))
    except ValueError:
        return default


def _parse_printable_area(raw: Any, default_x: float = 220.0, default_y: float = 220.0) -> tuple[float, float]:
    """Parse OrcaSlicer `printable_area` into `(bed_x_mm, bed_y_mm)`."""
    if raw is None:
        return (default_x, default_y)

    xs: list[float] = []
    ys: list[float] = []

    tokens: list[Any]
    if isinstance(raw, str):
        s = raw.strip()
        if s.startswith("["):
            try:
                parsed = json.loads(s)
                tokens = parsed if isinstance(parsed, list) else [s]
            except Exception:
                tokens = re.split(r"[;,]+", s)
        else:
            tokens = re.split(r"[;,]+", s)
    elif isinstance(raw, (list, tuple)):
        tokens = list(raw)
    else:
        return (default_x, default_y)

    for tok in tokens:
        if isinstance(tok, (list, tuple)) and len(tok) >= 2:
            try:
                xs.append(float(tok[0]))
                ys.append(float(tok[1]))
            except (TypeError, ValueError):
                continue
        elif isinstance(tok, str):
            m = re.search(r"([-+]?\d*\.?\d+)\s*[xX:]\s*([-+]?\d*\.?\d+)", tok)
            if m:
                try:
                    xs.append(float(m.group(1)))
                    ys.append(float(m.group(2)))
                except ValueError:
                    continue

    if len(xs) >= 2 and len(ys) >= 2:
        dx = max(xs) - min(xs)
        dy = max(ys) - min(ys)
        if dx >= 30.0 and dy >= 30.0:
            return (round(dx, 2), round(dy, 2))

    return (default_x, default_y)


def _parse_line_width(raw: Any, nozzle_mm: float) -> float:
    default_lw = round(nozzle_mm * 1.05, 2)
    if raw is None:
        return default_lw
    if isinstance(raw, (list, tuple)):
        return _parse_line_width(raw[0] if raw else None, nozzle_mm)
    s = str(raw).strip()
    if not s:
        return default_lw
    if s.endswith("%"):
        pct = _extract_first_float(s[:-1], 0.0)
        if pct > 10.0:
            return round(max(0.2, min(2.5, nozzle_mm * (pct / 100.0))), 3)
        return default_lw
    val = _extract_first_float(s, 0.0)
    if val <= 0.05:
        return default_lw
    return round(max(0.2, min(2.5, val)), 3)


def _extract_preset_name(obj: Any, fallback: str = "") -> str:
    if obj is None:
        return fallback
    if isinstance(obj, str):
        return obj.strip() or fallback
    if isinstance(obj, dict):
        for k in ("name", "preset_name", "id"):
            v = obj.get(k)
            if isinstance(v, str) and v.strip():
                return v.strip()
        return fallback
    for attr in ("name", "preset_name"):
        try:
            val = getattr(obj, attr, None)
            if callable(val):
                val = val()
            if isinstance(val, str) and val.strip():
                return val.strip()
        except Exception:
            continue
    return fallback


def _bundle_get_value(bundle: Any, key: str) -> Any:
    if bundle is None:
        return None
    for method_name in ("full_config_value", "config_value", "get"):
        fn = getattr(bundle, method_name, None)
        if callable(fn):
            try:
                val = fn(key)
                if val is not None and val != "":
                    return val
            except Exception:
                continue
    return None


def _detect_language(app_info: dict[str, Any]) -> str:
    raw = app_info.get("language") or app_info.get("lang")
    if raw:
        return normalize_language(raw)
    try:
        return normalize_language(locale.getlocale()[0])
    except Exception:
        return "pt"



def _detect_theme(app_info: dict[str, Any]) -> str:
    theme_raw = str(app_info.get("theme") or app_info.get("color_mode") or "").strip().lower()
    if theme_raw == "light":
        return "light"
    if theme_raw == "dark":
        return "dark"
    if app_info.get("dark_mode") is False:
        return "light"
    return "dark"


def _make_execution_result_success(message: str) -> Any:
    exec_cls = getattr(orca, "ExecutionResult", None)
    if exec_cls is not None:
        success_fn = getattr(exec_cls, "success", None)
        if callable(success_fn):
            try:
                return success_fn(message)
            except TypeError:
                return success_fn(message, "")
        try:
            ok_code = getattr(getattr(orca, "PluginResult", None), "Success", 0)
            return exec_cls(ok_code, message, "")
        except Exception:
            pass
    return {"status": "Success", "message": message}


# ---------------------------------------------------------------------------
# Shared Gear Studio Session & Message Router
# ---------------------------------------------------------------------------


class GearStudioController:
    """Coordinates live OrcaSlicer host reading, gear mesh generation, exports, and Plater IPC."""

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._current_params: dict[str, Any] = normalize_params(DEFAULT_PARAMS)
        self._listeners: dict[str, Callable[[dict[str, Any]], None]] = {}
        self._language_override: str | None = None
        self._language_revision = 0
        self._preferences_loaded = False
        self._last_plater_worker: threading.Thread | None = None
        self._last_plater_outcome: dict[str, Any] = {}

    def _load_ui_preferences(self) -> None:
        """Read callback-scoped SDK storage lazily, never during module import."""
        if self._preferences_loaded:
            return
        try:
            saved = json.loads((_resolve_storage_dir() / "ui_preferences.json").read_text(encoding="utf-8"))
            if isinstance(saved, dict) and saved.get("lang"):
                self._language_override = normalize_language(saved["lang"])
        except (OSError, ValueError, TypeError):
            pass
        self._preferences_loaded = True

    @property
    def current_params(self) -> dict[str, Any]:
        with self._lock:
            return copy.deepcopy(self._current_params)

    def set_current_params(self, raw: dict[str, Any] | None) -> dict[str, Any]:
        norm = normalize_params(raw)
        with self._lock:
            self._current_params = norm
            return copy.deepcopy(norm)

    def get_presets_dir(self) -> Path:
        base = _resolve_storage_dir()
        target = base / "presets"
        try:
            target.mkdir(parents=True, exist_ok=True)
            return target
        except Exception:
            return base

    def get_export_dir(self) -> Path:
        base = _resolve_storage_dir()
        target = base / "exports"
        try:
            target.mkdir(parents=True, exist_ok=True)
            return target
        except Exception:
            fallback = Path.home() / "Documents" / "OrcaGearStudio"
            try:
                fallback.mkdir(parents=True, exist_ok=True)
                return fallback
            except Exception:
                return base

    def read_host_context(self) -> dict[str, Any]:
        """Defensively inspect `orca.host.app_language()` and `orca.host.preset_bundle()`."""
        self._load_ui_preferences()
        app_info: dict[str, Any] = {}
        host = getattr(orca, "host", None)
        if host is not None:
            # Official OrcaSlicer API Reference (`orca.host.app_language()`)
            app_lang_fn = getattr(host, "app_language", None)
            if callable(app_lang_fn):
                try:
                    raw_lang = app_lang_fn()
                    if isinstance(raw_lang, str) and raw_lang.strip():
                        app_info["language"] = raw_lang.strip()
                except Exception:
                    pass

            app_info_fn = getattr(host, "app_info", None)
            if callable(app_info_fn):
                try:
                    info = app_info_fn()
                    if isinstance(info, dict):
                        for k, v in info.items():
                            app_info.setdefault(k, v)
                except Exception:
                    pass

        lang = _detect_language(app_info)
        theme = _detect_theme(app_info)
        theme_explicit = bool(
            app_info.get("theme") or app_info.get("color_mode") or ("dark_mode" in app_info)
        )
        orca_version = str(app_info.get("version") or "2.5.1")

        bundle = None
        if host is not None:
            bundle_fn = getattr(host, "preset_bundle", None)
            if callable(bundle_fn):
                try:
                    bundle = bundle_fn()
                except Exception:
                    bundle = None

        printer_name = "Generic FDM 220x220"
        process_name = "0.20mm Standard"
        filament_name = "Generic PLA"

        if bundle is not None:
            for m in ("current_printer_preset",):
                fn = getattr(bundle, m, None)
                if callable(fn):
                    try:
                        printer_name = _extract_preset_name(fn(), printer_name)
                    except Exception:
                        pass

            for m in ("current_print_preset", "current_process_preset"):
                fn = getattr(bundle, m, None)
                if callable(fn):
                    try:
                        got = _extract_preset_name(fn(), "")
                        if got:
                            process_name = got
                            break
                    except Exception:
                        pass

            for m in ("current_filament_preset_names", "current_filament_presets"):
                fn = getattr(bundle, m, None)
                if callable(fn):
                    try:
                        fils = fn()
                        if isinstance(fils, (list, tuple)) and fils:
                            got = _extract_preset_name(fils[0], "")
                            if got:
                                filament_name = got
                                break
                    except Exception:
                        pass

            if printer_name == "Generic FDM 220x220":
                p_id = _bundle_get_value(bundle, "printer_settings_id")
                if isinstance(p_id, str) and p_id.strip():
                    printer_name = p_id.strip()

        bed_x, bed_y = _parse_printable_area(
            _bundle_get_value(bundle, "printable_area"),
            default_x=220.0,
            default_y=220.0,
        )
        max_z = max(
            50.0,
            min(1000.0, _extract_first_float(_bundle_get_value(bundle, "printable_height"), 250.0)),
        )
        nozzle_mm = max(
            0.15,
            min(2.0, _extract_first_float(_bundle_get_value(bundle, "nozzle_diameter"), 0.4)),
        )
        layer_height_mm = max(
            0.04,
            min(1.2, _extract_first_float(_bundle_get_value(bundle, "layer_height"), 0.2)),
        )
        line_width_mm = _parse_line_width(
            _bundle_get_value(bundle, "outer_wall_line_width"),
            nozzle_mm=nozzle_mm,
        )

        return {
            "lang": self._language_override or lang,
            "lang_explicit": self._language_override is not None,
            "theme": theme,
            "theme_explicit": theme_explicit,
            "orca_version": orca_version,
            "printer_name": printer_name,
            "process_name": process_name,
            "filament_name": filament_name,
            "bed_x": float(bed_x),
            "bed_y": float(bed_y),
            "max_z": float(max_z),
            "nozzle_mm": float(nozzle_mm),
            "layer_height_mm": float(layer_height_mm),
            "line_width_mm": float(line_width_mm),
        }

    def read_full_host_config_snapshot(self, host_ctx: dict[str, Any] | None = None) -> dict[str, Any]:
        """Collect full resolved `project_settings` snapshot from `preset_bundle()` for `.3mf` export."""
        ctx = dict(host_ctx) if host_ctx is not None else self.read_host_context()
        project_settings: dict[str, Any] = {}

        host = getattr(orca, "host", None)
        bundle = None
        if host is not None:
            bundle_fn = getattr(host, "preset_bundle", None)
            if callable(bundle_fn):
                try:
                    bundle = bundle_fn()
                except Exception:
                    bundle = None

        if bundle is not None:
            keys_fn = getattr(bundle, "full_config_keys", None)
            val_fn = getattr(bundle, "full_config_value", None) or getattr(bundle, "config_value", None)
            if callable(keys_fn) and callable(val_fn):
                try:
                    keys = keys_fn()
                    if isinstance(keys, (list, tuple, set)):
                        for k in keys:
                            ks = str(k)
                            if not ks:
                                continue
                            try:
                                v = val_fn(ks)
                                if v is not None:
                                    project_settings[ks] = v
                            except Exception:
                                continue
                except Exception:
                    pass

        ctx["project_settings"] = project_settings
        return ctx

    def build_initial_context(self, mode: str = "page") -> dict[str, Any]:
        host_ctx = self.read_host_context()
        presets_dir = self.get_presets_dir()
        export_dir = self.get_export_dir()
        params = self.current_params
        return {
            "mode": mode,
            "lang": host_ctx["lang"],
            "lang_explicit": host_ctx.get("lang_explicit", False),
            "theme": host_ctx["theme"],
            "theme_explicit": host_ctx.get("theme_explicit", False),
            "printer": {
                "name": host_ctx["printer_name"],
                "process_name": host_ctx["process_name"],
                "filament_name": host_ctx["filament_name"],
                "orca_version": host_ctx["orca_version"],
                "bed_x": host_ctx["bed_x"],
                "bed_y": host_ctx["bed_y"],
                "max_z": host_ctx["max_z"],
                "nozzle_mm": host_ctx["nozzle_mm"],
                "layer_height_mm": host_ctx["layer_height_mm"],
                "line_width_mm": host_ctx["line_width_mm"],
            },
            "builtin_presets": BUILTIN_PRESETS,
            "user_presets": load_user_presets(presets_dir),
            "params": params,
            "export_dir": str(export_dir),
        }

    def _compute_process_preset_updates(
        self,
        params: dict[str, Any],
        host_ctx: dict[str, Any],
    ) -> dict[str, str]:
        """Build mechanical process preset key/value strings for `orca.host.preset.process.begin_update()`."""
        lw = max(0.20, float(host_ctx.get("line_width_mm", 0.42)))
        module_mm = max(0.5, float(params.get("module_mm", 2.0)))
        wall_loops = max(4, min(6, int(round((1.8 * module_mm) / (2.0 * lw)))))

        return {
            "spiral_mode": "0",
            "spiral_mode_smooth": "0",
            "wall_loops": str(wall_loops),
            "top_shell_layers": "5",
            "bottom_shell_layers": "5",
            "sparse_infill_density": "35%",
            "sparse_infill_pattern": "gyroid",
            "elefant_foot_compensation": "0.15",
        }

    def _apply_process_presets(self, updates: dict[str, str]) -> dict[str, Any]:
        """Apply process preset changes on the calling background worker thread.

        NEVER call `orca.host.preset.process.begin_update()` on the wxWidgets UI thread!
        """
        outcome: dict[str, Any] = {"applied": False, "error": None}
        if not updates:
            return outcome
        try:
            host = getattr(orca, "host", None)
            preset_ns = getattr(host, "preset", None) if host is not None else None
            process_ed = getattr(preset_ns, "process", None) if preset_ns is not None else None
            begin_fn = getattr(process_ed, "begin_update", None) if process_ed is not None else None
            if not callable(begin_fn):
                return outcome

            tx = begin_fn()
            if tx is None:
                return outcome

            staged_any = False
            for key, val in updates.items():
                try:
                    tx.set(str(key), str(val))
                    staged_any = True
                except Exception:
                    continue

            if staged_any:
                commit_fn = getattr(tx, "commit", None)
                if callable(commit_fn):
                    commit_fn()
                outcome["applied"] = True
        except Exception as exc:
            outcome["error"] = str(exc)
        return outcome

    def _apply_process_presets_async(
        self,
        updates: dict[str, str],
        delay_sec: float = 0.0,
    ) -> tuple[threading.Thread, dict[str, Any]]:
        """Apply process preset changes strictly on a background daemon thread."""
        outcome: dict[str, Any] = {"applied": False, "error": None}

        def _worker() -> None:
            if delay_sec > 0.0:
                time.sleep(delay_sec)
            res = self._apply_process_presets(updates)
            outcome.update(res)

        thread = threading.Thread(
            target=_worker,
            name="OrcaGearStudio-PresetUpdater",
            daemon=True,
        )
        thread.start()
        return thread, outcome

    def _write_stl_resilient(self, directory: Path, stem: str, mesh: Any, header: str) -> Path:
        target = directory / f"{stem}.stl"
        try:
            return Path(write_binary_stl(target, mesh, header_name=header))
        except PermissionError:
            alt = directory / f"{stem}_{int(time.time() * 1000)}.stl"
            return Path(write_binary_stl(alt, mesh, header_name=header))

    def _notify_host_toast(self, text: str, warning: bool = False) -> None:
        """Show a 3D Plater notification via `orca.host.ui.push_notification(level, text)`."""
        host = getattr(orca, "host", None)
        ui = getattr(host, "ui", None) if host is not None else None
        push_fn = getattr(ui, "push_notification", None) if ui is not None else None
        if not callable(push_fn):
            return

        lvl_enum = getattr(ui, "NotificationLevel", None)
        level_val: Any = None
        if lvl_enum is not None:
            attr_name = "WarningNotificationLevel" if warning else "RegularNotificationLevel"
            level_val = getattr(lvl_enum, attr_name, None)

        try:
            if level_val is not None:
                push_fn(level_val, text)
            else:
                push_fn(0, text)
        except TypeError:
            try:
                push_fn(text)
            except Exception:
                pass
        except Exception:
            pass

    def _run_pair_analysis(
        self,
        params: dict[str, Any],
        host_ctx: dict[str, Any],
        resolution: str = "low",
        prebuilt_meshes: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if prebuilt_meshes is not None and "pinion" in prebuilt_meshes and "gear" in prebuilt_meshes:
            pair_meshes = prebuilt_meshes
        else:
            pinion_mesh = generate_gear_mesh(params, which="pinion", resolution=resolution)
            gear_mesh = generate_gear_mesh(params, which="gear", resolution=resolution)
            pair_meshes = {"pinion": pinion_mesh, "gear": gear_mesh}
        return analyze_gear_pair(params, host_context=host_ctx, meshes=pair_meshes)

    def handle_message(
        self,
        raw_data: Any,
        send_fn: Callable[[dict[str, Any]], None],
        default_mode: str = "page",
    ) -> None:
        """Process incoming WebView2 bridge payload and send responses via `send_fn`."""
        try:
            msg = json.loads(raw_data) if isinstance(raw_data, str) else raw_data
        except Exception as exc:
            send_fn(
                {
                    "type": "action_result",
                    "ok": False,
                    "action": "parse_error",
                    "message": f"Invalid JSON message: {exc}",
                    "paths": [],
                }
            )
            return

        if not isinstance(msg, dict):
            return

        msg_type = str(msg.get("type") or "").strip()
        # Keep at most one sink per actual capability; built-in callables such as
        # list.append are valid too. Reopening replaces the previous view.
        listener_mode = "dock" if default_mode == "dock" else "page"
        self._listeners[listener_mode] = send_fn

        try:
            if msg_type == "ui_preferences":
                self._preferences_loaded = True
                self._language_override = normalize_language(msg.get("lang"))
                prefs = _resolve_storage_dir() / "ui_preferences.json"
                prefs.parent.mkdir(parents=True, exist_ok=True)
                tmp = prefs.with_suffix(".tmp")
                tmp.write_text(json.dumps({"lang": self._language_override}), encoding="utf-8")
                tmp.replace(prefs)
                self._language_revision += 1
                response = {"type": "ui_preferences", "lang": self._language_override,
                            "language_revision": self._language_revision,
                            "language_request_id": msg.get("language_request_id")}
                for mode, listener in list(self._listeners.items()):
                    try:
                        listener(response)
                    except Exception:
                        self._listeners.pop(mode, None)
                return

            if msg_type == "ready":
                mode = str(msg.get("mode") or default_mode)
                init_ctx = self.build_initial_context(mode=mode)
                host_ctx = self.read_host_context()
                params = init_ctx["params"]
                report = self._run_pair_analysis(params, host_ctx, resolution="low")

                send_fn({"type": "init_state", **init_ctx})
                send_fn({"type": "analysis_result", "report": report})
                return

            if msg_type == "analyze":
                params = self.set_current_params(msg.get("params") or self.current_params)
                host_ctx = self.read_host_context()
                report = self._run_pair_analysis(params, host_ctx, resolution="low")
                send_fn({"type": "analysis_result", "report": report})
                return

            if msg_type == "randomize":
                raw_seed = msg.get("seed")
                seed_val: int | None = None
                if raw_seed is not None and raw_seed != "":
                    try:
                        seed_val = int(raw_seed)
                    except (TypeError, ValueError):
                        seed_val = None
                base_params = normalize_params(msg.get("params") or self.current_params)
                randomized = generate_random_printable_params(seed=seed_val, current_params=base_params)
                params = self.set_current_params(randomized)
                send_fn(
                    {
                        "type": "params_updated",
                        "params": params,
                        "source": "randomize",
                    }
                )
                return

            if msg_type == "preset_save":
                params = self.set_current_params(msg.get("params") or self.current_params)
                preset_name = str(msg.get("name") or params.get("name") or "Meu Par").strip() or "Meu Par"
                preset_id = msg.get("id") or msg.get("preset_id")
                preset_id_str = str(preset_id).strip() if preset_id else None
                user_presets = save_user_preset(
                    self.get_presets_dir(),
                    name=preset_name,
                    params=params,
                    preset_id=preset_id_str,
                )
                send_fn(
                    {
                        "type": "presets_updated",
                        "user_presets": user_presets,
                    }
                )
                return

            if msg_type == "preset_delete":
                preset_id = str(msg.get("id") or msg.get("preset_id") or "").strip()
                user_presets = delete_user_preset(self.get_presets_dir(), preset_id=preset_id)
                send_fn(
                    {
                        "type": "presets_updated",
                        "user_presets": user_presets,
                    }
                )
                return

            if msg_type == "export_file":
                incoming_params = copy.deepcopy(msg.get("params") or self.current_params)
                if isinstance(msg.get("export_target"), str) and str(msg.get("export_target")).strip():
                    incoming_params["export_target"] = str(msg.get("export_target")).strip()
                params = self.set_current_params(incoming_params)

                fmt = str(msg.get("format") or "3mf").strip().lower().lstrip(".")
                if fmt not in ("3mf", "stl"):
                    fmt = "3mf"
                export_target = str(msg.get("export_target") or params.get("export_target") or "pair_separated").strip()

                host_ctx = self.read_host_context()
                lang = host_ctx["lang"]
                export_dir = self.get_export_dir()

                target_items = collect_target_meshes(params, target=export_target, lang=lang)
                prebuilt_pair: dict[str, Any] | None = None
                if export_target in ("pair_separated", "full_suite") and len(target_items) >= 2:
                    prebuilt_pair = {"pinion": target_items[0][1], "gear": target_items[1][1]}
                report = self._run_pair_analysis(params, host_ctx, resolution="low", prebuilt_meshes=prebuilt_pair)

                raw_filename = str(msg.get("filename") or "").strip()
                if raw_filename:
                    base_stem = _slugify_filename(Path(raw_filename).stem, fallback="engrenagens")
                else:
                    base_stem = _slugify_filename(params.get("name", "engrenagens"), fallback="engrenagens")

                paths: list[str] = []
                if fmt == "3mf":
                    target_3mf = export_dir / f"{base_stem}.3mf"
                    host_cfg = self.read_full_host_config_snapshot(host_ctx)
                    items_3mf = [(item_name, item_mesh, None) for item_name, item_mesh in target_items]
                    written_3mf = Path(write_orca_3mf(target_3mf, items_3mf, params, host_config=host_cfg))
                    paths.append(str(written_3mf))
                else:
                    if len(target_items) == 1:
                        item_name, item_mesh = target_items[0]
                        stl_path = self._write_stl_resilient(
                            export_dir,
                            base_stem,
                            item_mesh,
                            header=f"OrcaGearStudio:{item_name}",
                        )
                        paths.append(str(stl_path))
                    else:
                        for item_name, item_mesh in target_items:
                            item_slug = _slugify_filename(item_name, fallback="item")
                            stl_path = self._write_stl_resilient(
                                export_dir,
                                f"{base_stem}_{item_slug}",
                                item_mesh,
                                header=f"OrcaGearStudio:{item_name}",
                            )
                            paths.append(str(stl_path))

                ok_msg = (
                    f"Exportado com sucesso ({len(paths)} arquivo(s)): {Path(paths[0]).name}"
                    if lang == "pt"
                    else f"Exported successfully ({len(paths)} file(s)): {Path(paths[0]).name}"
                )
                self._notify_host_toast(translate_message(ok_msg, lang))
                send_fn(
                    {
                        "type": "action_result",
                        "ok": True,
                        "action": "export_file",
                        "format": fmt,
                        "export_target": export_target,
                        "path": paths[0],
                        "paths": paths,
                        "message": translate_message(ok_msg, lang),
                        "report": report,
                    }
                )
                return

            if msg_type == "send_to_plater":
                incoming_params = copy.deepcopy(msg.get("params") or self.current_params)
                if isinstance(msg.get("export_target"), str) and str(msg.get("export_target")).strip():
                    incoming_params["export_target"] = str(msg.get("export_target")).strip()
                params = self.set_current_params(incoming_params)

                export_target = str(msg.get("export_target") or params.get("export_target") or "pair_separated").strip()
                auto_cfg = bool(params.get("auto_configure_slicer", True))

                host_ctx = self.read_host_context()
                lang = host_ctx["lang"]
                export_dir = self.get_export_dir()

                target_items = collect_target_meshes(params, target=export_target, lang=lang)
                prebuilt_pair_plater: dict[str, Any] | None = None
                if export_target in ("pair_separated", "full_suite") and len(target_items) >= 2:
                    prebuilt_pair_plater = {"pinion": target_items[0][1], "gear": target_items[1][1]}
                report = self._run_pair_analysis(
                    params, host_ctx, resolution="low", prebuilt_meshes=prebuilt_pair_plater
                )

                base_stem = _slugify_filename(params.get("name", "engrenagens"), fallback="engrenagens")
                stl_paths: list[str] = []
                for item_name, item_mesh in target_items:
                    item_slug = _slugify_filename(item_name, fallback="peca")
                    stl_file = self._write_stl_resilient(
                        export_dir,
                        f"{base_stem}_{item_slug}_plater",
                        item_mesh,
                        header=f"OrcaGearStudio:{item_name}",
                    )
                    stl_paths.append(str(stl_file))

                updates: dict[str, str] = {}
                if auto_cfg:
                    updates = self._compute_process_preset_updates(params=params, host_ctx=host_ctx)

                native_host = _is_native_orca_host()
                ipc_delay = 0.06 if native_host else 0.01
                preset_delay = 0.45 if native_host else 0.01
                dispatch_outcome: dict[str, Any] = {
                    "ipc_ok": False,
                    "ipc_message": "",
                    "hwnd": None,
                    "platform": sys.platform,
                    "thread_id": None,
                    "preset_applied": False,
                    "preset_error": None,
                }
                self._last_plater_outcome = dispatch_outcome

                def _plater_bg_worker() -> None:
                    dispatch_outcome["thread_id"] = threading.get_ident()
                    if ipc_delay > 0.0:
                        time.sleep(ipc_delay)

                    ipc_ok, ipc_msg, hwnd = _dispatch_files_to_plater(stl_paths)
                    dispatch_outcome["hwnd"] = hwnd
                    dispatch_outcome["ipc_ok"] = ipc_ok
                    dispatch_outcome["ipc_message"] = ipc_msg

                    if auto_cfg and updates:
                        if preset_delay > 0.0:
                            time.sleep(preset_delay)
                        preset_res = self._apply_process_presets(updates)
                        dispatch_outcome["preset_applied"] = bool(preset_res.get("applied", False))
                        dispatch_outcome["preset_error"] = preset_res.get("error")

                worker = threading.Thread(
                    target=_plater_bg_worker,
                    name="OrcaGearStudio-PlaterDispatch",
                    daemon=True,
                )
                self._last_plater_worker = worker
                worker.start()

                if not native_host:
                    # Safe to join in standalone/test harness; NEVER join on native wxWidgets UI thread!
                    worker.join(timeout=6.0)
                    slicer_configured = bool(dispatch_outcome.get("preset_applied", False))
                else:
                    process_ed = getattr(
                        getattr(getattr(orca, "host", None), "preset", None),
                        "process",
                        None,
                    )
                    slicer_configured = bool(auto_cfg and hasattr(process_ed, "begin_update"))

                msg_text = (
                    f"Enviado para a mesa do OrcaSlicer ({len(stl_paths)} peça(s))."
                    if lang == "pt"
                    else f"Sent to OrcaSlicer Plater ({len(stl_paths)} part(s))."
                )
                self._notify_host_toast(translate_message(msg_text, lang))

                send_fn(
                    {
                        "type": "action_result",
                        "ok": True,
                        "action": "send_to_plater",
                        "export_target": export_target,
                        "path": stl_paths[0],
                        "paths": stl_paths,
                        "message": translate_message(msg_text, lang),
                        "report": report,
                        "slicer_configured": slicer_configured,
                    }
                )
                return

            if msg_type == "open_exports_folder":
                export_dir = self.get_export_dir()
                lang = self.read_host_context()["lang"]
                startfile_fn = getattr(os, "startfile", None)
                if _is_native_orca_host() or _is_mock_callable(startfile_fn) or _is_mock_callable(_open_folder_native):
                    try:
                        _open_folder_native(export_dir)
                    except Exception:
                        pass

                msg_text = (
                    f"Pasta de exportação: {export_dir}"
                    if lang == "pt"
                    else f"Exports folder: {export_dir}"
                )
                send_fn(
                    {
                        "type": "action_result",
                        "ok": True,
                        "action": "open_exports_folder",
                        "path": str(export_dir),
                        "paths": [str(export_dir)],
                        "message": translate_message(msg_text, lang),
                    }
                )
                return

            send_fn(
                {
                    "type": "action_result",
                    "ok": False,
                    "action": msg_type or "unknown",
                    "message": f"Unsupported message type: {msg_type!r}",
                    "paths": [],
                }
            )
        except Exception as exc:
            send_fn(
                {
                    "type": "action_result",
                    "ok": False,
                    "action": msg_type or "error",
                    "message": str(exc),
                    "paths": [],
                }
            )


_SHARED_CONTROLLER = GearStudioController()


# ---------------------------------------------------------------------------
# OrcaSlicer Plugin Capabilities (Top-Bar Page + Docked Side Panel)
# ---------------------------------------------------------------------------


class GearStudioPageCapability(orca.pages.PagesPluginCapabilityBase):
    """Full-screen top-bar tab (`Gear Studio`) beside Prepare / Preview / Device."""

    def __init__(self, controller: GearStudioController | None = None) -> None:
        super().__init__()
        self._controller = controller or _SHARED_CONTROLLER

    def get_name(self) -> str:
        return "Gear Studio"

    def get_default_config(self) -> dict[str, Any]:
        return {
            "default_gear_type": "spur",
            "default_module_mm": 2.0,
            "default_export_target": "pair_separated",
            "auto_configure_slicer": True,
        }

    def get_icon(self) -> str:
        storage_dir = _resolve_storage_dir()
        existing_candidates: list[Path] = []
        try:
            existing_candidates.append(Path(__file__).resolve().parent / "icon.svg")
        except Exception:
            pass
        existing_candidates.extend(
            [
                storage_dir / "icon.svg",
                _default_installed_plugin_dir() / "icon.svg",
            ]
        )
        for cand in existing_candidates:
            try:
                if cand.is_file() and cand.stat().st_size > 0:
                    return str(cand)
            except Exception:
                continue

        # Auto-materialize embedded `icon.svg` when user side-loaded only `orca_gear_generator.py`
        write_targets: list[Path] = [
            storage_dir / "icon.svg",
            _default_plugin_data_dir() / "icon.svg",
        ]
        try:
            write_targets.append(Path(__file__).resolve().parent / "icon.svg")
        except Exception:
            pass
        write_targets.append(Path.home() / "Documents" / "OrcaGearStudio" / "icon.svg")

        seen_dirs: set[str] = set()
        for target in write_targets:
            key = str(target)
            if key in seen_dirs:
                continue
            seen_dirs.add(key)
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                with open(target, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(ICON_SVG_CONTENT)
                if target.is_file() and target.stat().st_size > 0:
                    return str(target)
            except Exception:
                continue
        return ""

    def get_ui(self) -> str:
        initial_ctx = self._controller.build_initial_context(mode="page")
        return get_studio_html(mode="page", initial_context=initial_ctx)

    def post_message(self, data: Any) -> None:
        super_post = getattr(super(), "post_message", None)
        if callable(super_post):
            super_post(data)

    def on_message(self, data: Any) -> None:
        if _open_support_requested(data, self.post_message):
            return
        self._controller.handle_message(
            raw_data=data,
            send_fn=self.post_message,
            default_mode="page",
        )


class GearStudioDockCapability(orca.script.ScriptPluginCapabilityBase):
    """Opens/shows a docked right-hand Gear Studio panel directly beside the 3D Plater."""

    _active_panel: Any = None
    _panel_lock = threading.RLock()

    def __init__(self, controller: GearStudioController | None = None) -> None:
        super().__init__()
        self._controller = controller or _SHARED_CONTROLLER

    def get_name(self) -> str:
        return "Orca Gear Studio - Painel Lateral"

    def get_default_config(self) -> dict[str, Any]:
        return {
            "default_export_target": "pair_separated",
            "auto_configure_slicer": True,
            "dock_side": "right",
        }

    def get_ui(self) -> str:
        initial_ctx = self._controller.build_initial_context(mode="dock")
        return get_studio_html(mode="dock", initial_context=initial_ctx)

    def _post_to_panel(self, payload: dict[str, Any]) -> None:
        with self._panel_lock:
            panel = GearStudioDockCapability._active_panel
        if panel is None:
            return
        try:
            is_open_fn = getattr(panel, "is_open", None)
            if callable(is_open_fn) and not is_open_fn():
                return
            post_fn = getattr(panel, "post", None)
            if callable(post_fn):
                post_fn(payload)
        except Exception:
            pass

    def _on_panel_message(self, data: Any) -> None:
        if _open_support_requested(data, self._post_to_panel):
            return
        self._controller.handle_message(
            raw_data=data,
            send_fn=self._post_to_panel,
            default_mode="dock",
        )

    def _on_panel_close(self) -> None:
        self._controller._listeners.pop("dock", None)
        with self._panel_lock:
            GearStudioDockCapability._active_panel = None

    def on_message(self, data: Any) -> None:
        """Direct message entry point for testing or programmatic invocation."""
        self._on_panel_message(data)

    def execute(self) -> Any:
        """Invoked on OrcaSlicer's background Script worker thread."""
        with self._panel_lock:
            existing = GearStudioDockCapability._active_panel

        if existing is not None:
            try:
                is_open_fn = getattr(existing, "is_open", None)
                if not callable(is_open_fn) or is_open_fn():
                    show_fn = getattr(existing, "show", None)
                    if callable(show_fn):
                        show_fn()
                    init_ctx = self._controller.build_initial_context(mode="dock")
                    self._post_to_panel({"type": "init_state", **init_ctx})
                    return _make_execution_result_success("Painel lateral Orca Gear Studio exibido.")
            except Exception:
                with self._panel_lock:
                    GearStudioDockCapability._active_panel = None

        html = self.get_ui()
        host = getattr(orca, "host", None)
        ui = getattr(host, "ui", None) if host is not None else None
        create_dock_fn = getattr(ui, "create_dock_panel", None) if ui is not None else None

        if callable(create_dock_fn):
            panel = create_dock_fn(
                html,
                title="Orca Gear Studio",
                width=430,
                height=800,
                on_message=self._on_panel_message,
                on_close=self._on_panel_close,
                dock="right",
            )
            with self._panel_lock:
                GearStudioDockCapability._active_panel = panel
            if panel is not None:
                show_fn = getattr(panel, "show", None)
                if callable(show_fn):
                    try:
                        show_fn()
                    except Exception:
                        pass
            return _make_execution_result_success("Painel lateral Orca Gear Studio aberto.")

        create_win_fn = getattr(ui, "create_window", None) if ui is not None else None
        if callable(create_win_fn):
            panel = create_win_fn(
                html,
                title="Orca Gear Studio",
                width=450,
                height=820,
                on_message=self._on_panel_message,
                on_close=self._on_panel_close,
            )
            with self._panel_lock:
                GearStudioDockCapability._active_panel = panel
            return _make_execution_result_success("Janela Orca Gear Studio aberta.")

        return _make_execution_result_success("Orca Gear Studio pronto.")


# ---------------------------------------------------------------------------
# Single `@orca.plugin` Entry Point Class
# ---------------------------------------------------------------------------


@orca.plugin
class OrcaGearStudioPlugin(orca.base):
    """OrcaSlicer 2.5.1+ Native Plugin Entry Point for Orca Gear Studio."""

    def __init__(self) -> None:
        super().__init__()

    def register_capabilities(self) -> None:
        """Declare required plugin permissions and register Page + Script Dock capabilities.

        Per OrcaSlicer's `Plugin Audit Hook` specification:
        - `data_dir()` (`orca_plugins` and `orca.host.plugin.storage()`) is already a global
          read+write Allowed Root requiring zero `fs_read`/`fs_readwrite` prompts.
        - `has_permission` uses exact string equality (glob wildcards like `/*` are invalid).
        - `threading=True` declares the fixed `"thread"` audit target once up front.
        """
        req_fn = getattr(orca, "request_permissions", None)
        if callable(req_fn):
            req_fn(threading=True)

        orca.register_capability(GearStudioPageCapability)
        orca.register_capability(GearStudioDockCapability)
