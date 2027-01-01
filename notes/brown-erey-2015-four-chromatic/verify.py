#!/usr/bin/env python3
"""Exact offline checker for the four-chromatic Brown--Erey note.

Catalogue records: Olivier Lalonde, EJC 32(1) (2025), P1.18,
doi:10.37236/12506, Section 3.1 and Table 1; hosted by Brendan McKay:
https://users.cecs.anu.edu.au/~bdm/data/graphs.html
https://users.cecs.anu.edu.au/~bdm/data/crit/crit_N_4.g6 (N=6,...,12).

The complete-list input is credited to those authors, NOT regenerated
by this program. The data below are normalized graph6 ASCII records,
one LF after each row, in the source order, losslessly compressed in
four contiguous chunks. The finite size follows from the proof in
README.md. This checker uses only exact integers and standard Python.
"""
import base64
import functools
import hashlib
import zlib


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# Ordinary polynomial coefficient lists in ascending degree order.
def trim(a):
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def add(a, b):
    out = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def sub(a, b):
    return add(a, [-x for x in b])


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return trim(out)


def power(a, k):
    require(k >= 0, "nonnegative exponent")
    out = [1]
    while k:
        if k & 1:
            out = mul(out, a)
        k //= 2
        if k:
            a = mul(a, a)
    return out


def product(*polys):
    out = [1]
    for a in polys:
        out = mul(out, a)
    return out


def polynomials(q0):
    r = [q0 - 1, 1]  # r = (q0-1)+z
    r1, r2, r3 = sub(r, [1]), sub(r, [2]), sub(r, [3])
    rp1 = add(r, [1])
    pN = power(r, 2)
    D = mul(r1, add(pN, [1]))
    AN = product(rp1, add(mul(r1, D), pN),
                 add(mul(r2, D), mul([3], pN)))
    AD = product(power(r, 3), power(D, 2))
    CN = add(mul(r3, D), mul([6], pN))
    CD = mul(r, D)
    TN = product(rp1, add(mul([3], mul(r1, D)), mul([2], pN)),
                 add(mul(r2, D), mul([2], pN)))
    TD = mul([3], AD)
    UN = product(r1, r2, sub(power(r, 4), [1]))
    UD = power(r, 6)
    return AN, AD, CN, CD, TN, TD, UN, UD


def check_polynomials():
    AN, AD, *_ = polynomials(5)
    coeff = sub(AD, AN)
    require(coeff[::-1] == [2, 57, 707, 4980, 21753,
                            60187, 102617, 97981, 39714],
            "A_D-A_N identity")
    require(min(coeff) > 0, "A<1")
    print("A_D-A_N: 9 positive coefficients, degree 8, minimum 2")
    # q0, m, a, c, t, degree, exact min coefficient
    cert = [(5, 13, 63, 8, 0, 718, 90),
            (5, 13, 54, 4, 10, 711, 4723920),
            (6, 10, 49, 4, 0, 576, 50),
            (7, 9, 44, 4, 0, 531, 40),
            (8, 8, 39, 4, 0, 486, 30),
            (9, 7, 34, 4, 0, 441, 20)]
    checked = 0
    for q0, m, a, c, t, degree, minimum in cert:
        AN, AD, CN, CD, TN, TD, UN, UD = polynomials(q0)
        left = product(power(UN, 20), power(AD, a),
                       power(CD, c), power(TD, t))
        right = product(power(UD, 20), power(AN, a),
                        power(CN, c), power(TN, t))
        coeff = sub(left, right)
        require(len(coeff) - 1 == degree and min(coeff) == minimum
                and minimum > 0, "polynomial positivity certificate")
        checked += len(coeff)
        print(f"q0={q0} m={m} a={a} c={c} t={t}: "
              f"degree {degree}, min coefficient {minimum}, all positive")
    require(checked == 3469, "certificate count")
    print("six certificates: 3469 positive coefficients")


# Decode the graph6 representation for n<=62 (our input is n=6..12).
def decode(row, n):
    require(row[0] == n + 63 and len(row) == 1 + (n*(n-1)+11)//12,
            "graph6 header/length")
    require(all(63 <= b <= 126 for b in row), "graph6 ASCII alphabet")
    adj = [0]*n
    k = 0
    for j in range(1, n):
        for i in range(j):
            bit = (row[1 + k//6] - 63) >> (5-k%6) & 1
            if bit:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    while k < 6*(len(row)-1):
        require(((row[1 + k//6] - 63) >> (5-k%6) & 1) == 0,
                "graph6 padding")
        k += 1
    return adj


# Exact existence/backtracking with canonical first introduction of colours.
# This is distinct from the counting recurrence below.
def colourable(adj, q):
    n = len(adj)
    chosen = 0
    order, earlier = [], []
    degrees = [a.bit_count() for a in adj]
    for _ in range(n):
        v = max((j for j in range(n) if not (chosen >> j & 1)),
                key=lambda j: (adj[j] & chosen).bit_count()*32 + degrees[j])
        earlier.append(adj[v] & chosen)
        chosen |= 1 << v
        order.append(v)
    colours = [0]*n

    def visit(i, used):
        if i == n:
            return True
        mask, forbidden = earlier[i], 0
        while mask:
            bit = mask & -mask
            mask ^= bit
            forbidden |= 1 << colours[bit.bit_length()-1]
        v = order[i]
        for colour in range(used):
            if forbidden >> colour & 1:
                continue
            colours[v] = colour
            if visit(i+1, used):
                return True
        if used < q:
            colours[v] = used
            return visit(i+1, used+1)
        return False

    return visit(0, 0)


# Anchored independent-colour-class recursion. If I includes the least
# vertex of S, choose its colour in k ways; none of S\I uses that colour.
def counts(adj, colour_counts):
    n = len(adj)
    N = 1 << n
    independent = bytearray(N)
    independent[0] = 1
    by_least = [[] for _ in range(n)]
    for S in range(1, N):
        b = S & -S
        v = b.bit_length()-1
        R = S ^ b
        if independent[R] and not (adj[v] & R):
            independent[S] = 1
            by_least[v].append(S)

    @functools.lru_cache(None)
    def F(S, k):
        if not S:
            return 1
        if not k:
            return 0
        if k == 1:
            return independent[S]
        v = (S & -S).bit_length()-1
        return k*sum(F(S ^ I, k-1) for I in by_least[v] if I & S == I)

    values = [F(N-1, q) for q in colour_counts]
    F.cache_clear()
    return values


def target(h, q):
    r = q - 1
    return r*(r-1)*(r-2)*(r**(h-3)-1)


def check_catalogue():
    # The exact concatenated data and each source-normalized part.
    raw = b"".join(zlib.decompress(base64.b85decode(s)) for s in DATA)
    require(len(raw) == 205925 and hashlib.sha256(raw).hexdigest() ==
            "8cf91003b1fef31c44b8e69e75f09731e883b8ddecf6bf38bfdaf0785e91ac46",
            "combined normalized catalogue hash")
    require(raw.endswith(b"\n"), "terminal LF")
    rows = raw[:-1].split(b"\n")
    require(len(rows) == 15981 and len(set(rows)) == 15981, "row count/uniqueness")
    expected = {
        6: (1, 5, "602c591d7dd97904e73c59d05f856b1b81228a90295c7fbf4fc5298af1e38fb1"),
        7: (2, 12, "38ea8ea0d63a8bf9c15a8de27749e7b4af0278a6fe783798930ef9b3600263fc"),
        8: (5, 35, "315f6126022d9c49ffe4341a6a9d5114d81614d9f7c37415ab086a827af9ec14"),
        9: (21, 168, "99382e1315e4b4901a4d72071072aa7b06e8b0fc90d13df4fdc520b9aa0ade08"),
        10: (150, 1500, "560084a4299d6d8fe60dfefc580fb733a9383dfea00ef1280bb137aecebf16b6"),
        11: (1221, 14652, "7cb4cfa692994986438ce55d3a75ce821d715953de3d93932943be79395b7025"),
        12: (14581, 189553, "a23e960528ea64065b1321b6dbb7c3615917a4800f7e46ad0ec93323b4dbbcac"),
    }
    # h=6,q=5 is a redundant regression; the proof handles h=6 directly.
    maxima = {6: [1200], 7: [5040, 31680, 134400, 443520],
              8: [16080, 131760, 690480], 9: [56160, 580320],
              10: [205920], 11: [715680], 12: [2301120]}
    gaps = {6: [312], 7: [1080, 5760, 21000, 60480],
            8: [8472, 55680, 242520], 9: [42120, 357120],
            10: [187272], 11: [857160], 12: [3990312]}
    pos = evals = edge_checks = 0
    for h, (number, length, sha) in expected.items():
        group = rows[pos:pos+number]
        pos += number
        source = b"\n".join(group) + b"\n"
        require(len(source) == length and hashlib.sha256(source).hexdigest() == sha,
                f"order {h} normalized hash")
        printed_max = [0]*len(maxima[h])
        q_values = list(range(5, 5+len(maxima[h])))
        for row in group:
            adj = decode(row, h)
            require(all(a.bit_count() >= 3 for a in adj), "min degree")
            require(not colourable(adj, 3) and colourable(adj, 4),
                    "chromatic number four")
            for j in range(h):
                for i in range(j):
                    if adj[i] >> j & 1:
                        adj[i] ^= 1 << j
                        adj[j] ^= 1 << i
                        require(colourable(adj, 3), "edge-criticality")
                        adj[i] ^= 1 << j
                        adj[j] ^= 1 << i
                        edge_checks += 1
            for index, (q, value) in enumerate(zip(q_values, counts(adj, q_values))):
                require(value < target(h, q), "strict critical-core bound")
                printed_max[index] = max(printed_max[index], value)
                evals += 1
        require(printed_max == maxima[h], "maximum colour counts")
        computed_gaps = [target(h, q)-v for q, v in zip(q_values, printed_max)]
        require(computed_gaps == gaps[h] and min(computed_gaps) > 0,
                "minimum gaps")
        print(f"h={h}: {number} rows, {length} bytes, SHA256 {sha}")
        for q, value, gap in zip(q_values, printed_max, computed_gaps):
            print(f"  q={q}: max P={value}, min B-P={gap}")
    require(pos == len(rows) and edge_checks == 347933 and evals == 16018,
            "catalogue check totals")
    print(f"catalogue {len(rows)} graphs, {edge_checks} edge-deletion validations")
    print(f"{evals} exact evaluations (16017 required, one h=6 regression)")
    print("all checks passed; catalogue completeness is from Lalonde/McKay")


# Compressed normalized public graph6 input; no network access is required.
DATA = (
    (
        "c-mBbS)-yn)9wBDr({+Ulu<;sEg(3djfgh-(Ea}Q6OvSgbG5e<hNOm7s|NLO+x?%R|IX|GGu*3J|KC(?uK9udd8EgF_)|P9^5>Zs"
        "E&1aW&-VXjlltZUA%DrUX>%ce-Sp_}hQCMY@pt&^X^%U3U;0OG{$r1wf8_5YEt}!_CjFD{*yGdiyql-b`|!8qe{;8a)4#=IN53yj"
        "|FPE}H~P7wyQ9}>u3!57<?wyO^A5Z2G28v$d|2l-I<Nk3PFI$g^gnWq!*x$yP4hBKmeb+C!yhTR(dRTJO@5!)t8QY^Pk7qCdb3ya"
        ")xQ^cZqj6Flf<Xt)!f@B?0V(w8L_JzF3<W>(^uW5E{0EJrjonM;niG`n%A2Br`K;gVyk*CHtZ_t^H2`Ytq!@{dh~r#?rerD)18_Y"
        "Q~FsgOLiyvYB7u0e+vIBS?O_-{2JD`I!aG}J$youUf0ulMc<dN`WL-7@^$uo!k>G+hgXMFtIL}2)yaeX^X(N|U(?d-4ZB~*Y<=Y0"
        "b{)I7ee}N$R!Z-3IK9?j_nSV-lJ0I+oW4!Oc9J}|qAQ(zyB~TU+2LH>>FUeF<6zS7m5wsIBR4PWKIi-51<O60Zwx0>g(v!7kzOpe"
        "FH-$^(cR5%X~$11ZQ>1kHFq~Rx<lom`xn>j+uS$Zt3gW6OSa=uM(>jDOZ8xPlzYx{c%O23r|01;hf_U$`G4zuU+mecF3IKud-`Ob"
        "RX+_qeRh}hK1y%T?v1Q;-_adP^TTs7NFv=yf5{|q*o`T>^E&xi!A>5hY+ss7aANY@y!n|+Y5Y54r?q;ATuN4bK>sVV=0fk1?i#ya"
        "=_p0NPki-NaN;}eENgbXXML>MS)Styy~^Rf`Xmu(S;P1F5nfL4YR}j5bm>*7Yz%ikc}nDa*_sClV|Q-IkM=i}h_Y~!+lsAu)*bPF"
        "3$`k<8@m(N!TQLx?73mum|e4u@9EvGm+;(acpusO!dWb*ux5J&5@AJjeO~SuT-M4eWO`XTmBsEYtKSzcVa;>RPDVd}sYFoyxUjVt"
        "`yH1Etw?NsZ*}|o#5HBn!umRX<s#*_Nz?cJFWi?W+YO?>NA{|*@7E`^H0;~7bIiYE^0&K9xm8(M5op<V%Jsa<YG$t<4{EQ5dpmFm"
        "Q|kUz^Xv6t4YIaffu#u}zE_X+ihs5>(MoN>*0t}N?{o6uR`1Yrxi404@5JSx-ZHCf?>jib=BMWtWZwsTRr~(W>Ho~(&L>Hdk}H~2"
        "GyPxkpULpN>h0T$dmsK+w8_J<jb9V?o;0$<WKTb<?^`2(()SaK9~J4BUPpHF)bLvVyy=JOhyFjDRc^ua`>H6LJ^#Ng^O*imY~VM~"
        "*!u^~u?}B&&-cuq*Yvbo9&UV{N?kZTdtTmm&!A%OC+mFj^+>teb^eFl3z6}49`Jj~9;W-^YioR4IkV4d`);jU?3!A73SbTL`LOf("
        "cM-iUvhM`G>y`5N<ohZv&v5<7OP|B@id4F_nZ4=%nvzvz*79{e{L0<I`{T3A_tTib-pY!eR`#LiYfGaawdd!xk3Q=E==-yy?9Xp}"
        "ZMx(Bme|^)!bsOrH@sig$)4Y{|M>N##z<kGCrOok*!~~Z`*qOq>!|HoW9!Vw`p<Ch<gAx^1?O_FvW~4sn-Lj!aM?&tR@Sq7FQ(mF"
        "+3~&FN3VQ4f%Sh6Y(0{`zaNzYeD<)Edyt3Z!q-Oj>d-F!($7-aC<1=Xd}<iKK{hTH+*hGBSGi+rNVidy#UQs`a7$1oiy5pZy%cG~"
        "_crbPmdl&utbWVCx%?0xE&uTE+V?-X$DWt>_dC-aB5&@cSMU7n$ez1@xqPOb8Ql0D5^D<kM)u)9u6JbpHQu|vZ;mEg=kUGp><0H$"
        "U)`R6@3Z#Oj?1}Iw}&rZgBD%YlE2?uZAUW0_kWO${aWI3MRez8(le3`eZSjD;*4Gj=>EP7ix~CmD*un)3&D703HL>08~6Vd{B*c}"
        "57vKJr#Jb_)-PR8HrIvhaJnpYdYwULc5fx*`~Rrd8rYmB-0<@y*Q|<+*%0FQPDf+G_swnXY>-dpmn_}KJvloME?2UBlRxbFVpeC("
        "hkviPGPo_$w0zEWhv?U&3wIXE%z65k+s3*L|M+}wy}<^8Y_whu_H8)p588^W`xou%FKvy_7an__K#U+fuK2xVm$g)ZOh!k=-t*7a"
        ">wxZwtjJAd89zdn)Zd^Z{$1s=stjxUpswvyz6PR4=KiziGTdF7FY517<+7n?$;RRKN=X-}`@}AB+fHSJuWfj~jnfbAk9+(N&oR%~"
        "^@+VbS#W*DZA+#LnJH&+ui0E*u0*zBKWCs9vZCZsp0dvxid!4%7iIFuWR=TdhxR-uH|*Y3r+%gXxSWsfQA!VG2G?;`H?WgZzOY@i"
        "bxD(7_<QozHidg3@-TZ&(0*ziT=TRHZ(!T~`0zv@w>iMtw0f;}T!xMMm<jnYP=4^-Wu<f<+@?{TvgSW*pUIwZJ22Sx*h)LJy$!#Y"
        "tekeXt)qVl+5HYOKV55Zrn9<CJJczoyfE32PCNHc4d-}xsqcx9lfT@L$c+JePWI}NK0)3t{Q9z@61goB(80vW3$&9v?#rY!KNYzD"
        "X~fTB_^iJxwi6*UOfRG?s7+>nh8T*-;R5{isdVn}e3I<{@arG<e4nY!^uTt>X;nHmIQNyI{M)0Qbhy2>$(|GszJ^>c!4?r;uw$5H"
        "kk9EcMY-|;+YIMup-&lPV<cDU4fVH8|A+T}%;A3byFZEt``i`Gp2&uLiFZ=W-|y8o`5*W)*M{#R^6%+4@cZ3TuE4)kyF(8)q<+po"
        "A3cKE?qaWG@Kb5ywjJJ!^1^%XiX+vp%p};uk}~$5aGzLf9emJ!t-^Per(fzn^ofP@7i~!4zEHNgpH;}&-H$T2KblkX>kK}9T5%aB"
        "=MveoMEC;5LSKKA{|b!yU~A3}aa}(c_S4j3y#+g?rM_(^u(s0;aNVGTARF?&2iYdNaQYFr$bL)g`nj6>=8E5o=DC2u2$t&%=0oXO"
        "zfqovzA$~KvKn()9lrO>@h8EM2b<d{a(3M@U!tury%(&XV6z1LP7FSd*q>o<5j&YhF~RpJ8+_hoGED9Em+Rp0{4)5#|4oo9B|n4$"
        "Yn@&y;1Jil8NS%7yuthJ8QvrR=L?RtsBd-uow+`$iG7^Iy)Rz;`UK}kR(cs>`}-bagcq~zhO%ly#NLCyyTCr!FLo}nPH?*kShvv5"
        "OZ|j0lQUaK*Lf*_gATT#{}*F{weT0w&*C4-QdsE1&hz^k)^=4Y@OQrDC5Wk>+HbI9M3=$8XGG?g6ZA)yFS93;KP%JtaQnZiTIW9z"
        "Ljg7>dURX;1uPl^t{7zI&V7nhs?|=vpk8<>e0JYovJ2XQW1isp3nr`dnqTRELf#<m3-@jAJtq9KZIkl7(pTL&sJPEfJ2)?Lra_Z}"
        "J;`Ezzx3P>=wDLb)Ba#g_i_HBeZyFcV2ObFkzsASi}%5MzcUP=Xp2W3PkYqmWpKk7_RQllO@7pN3Hma`M~DOW2G_M*CGVg8;m@1X"
        "b<j?DyyMy`*u$K}>u4w4tNh&KK3Em{-_zv@*tHGq80F!u{X!oEdNJtK&*F>kU+W(CFIoKLxSjZ>*-h>RE}gybf7Eee6D+t#67L60"
        "ABiqJ+6!WJW3^@1q;?=rU*O*{P8?)rZ86&@8FCU9H{6Fivxftgo>wl|2h%-DZ!UY<>4rG%;Xl#_afp5Sf^Uj{B#76DPVqJC>q%z;"
        "_9OPwJaGGei0&bm8L7zA9Iyw8A8i%mWnaI>Bi#NU%GEZ&cq-1l6TALlo4zI7^Tf=aV6O(58Sw_~9&lF<xQpn;j@jN^cJ>d>pA7FO"
        "_NU?UR`04jLL2g${R7M&#UuOEXTNX_YsG@SN`CZ~tuuH1X7(3-&`X7wF{{^UkA7tSEciV-{=<2rozEGDA?wV}0q1JSK13gg2dO;6"
        "xo4LE?s4Ei7Qlg|_1fp(Rm`GzQ6X;GRNo25^Yx{?BQLSEE_fDK^(ErOS0^|h9%Byn>J9dD!1?+We3o5}^b~C}u|-ABu~6vL81Ebj"
        "9_DzP_|5NC{yU2M9%xr9m-(gvPoCZ#V%H;E1Cz<4kC?wKEVR#86EOdi#5nhf;6^?m+wPLbl0)oyhuCwlvFQu3=p_?4e5t=-4c(3D"
        "0`(Cg;~a)Pi7fdHcBb9IKBz^#1zjUDW3!lr#+C2<0W$MA3#?uN&%^YhLi_Ml$8qik`2>uSrJP{J|0d$z1^-}%IiB?e^lpfEfTJj8"
        "ZYZ^Y3A_B+p$}bp0k<<sWH38JuVb@4XLwIZKqhOBd8i+$V1I`1W%g6nmF%*Fn1bkO47ic_j=Qo&`Tr@vRx}689mP1z{?PY-rT_3f"
        "hH}Sv#1`jHVo${LUFq2n+n!#?Ri5i-`UT8fTY$-l9bPIi*ndA>fSgY|@BKi&D*$ej$PdPnG>-V}G3MfaXLyeRw$32(lLE$j)Jx!U"
        "6_40z;7<3^C;M+A<a`5o&&L?^IH>~lgSuaZ0s8LpD*W2LTml{=`uGHXsYCfB_Q8ZWOV6_PjPH+@18+=aZx{Y>95|_83=a&~sW^{8"
        "ebeTE{P4+Q{}Vgut(N*ma9@D8N&ICTufQ#U-(j-B<eA32$U)J#hV3oEqRuY~<H}ag6O3#ANdNHq$NY-EBNx8IUwZ*^p?_uIEB3bn"
        "`M_sw95@e_ZdW3H%woZTuaKK1=Q1xaX4g*3@&ecFk9r{ZxAX>k8!ctTPO-TLU$2Kt<pJ_}vV1E4if-+@c-14%%;Vp|p3L9Mk)4H#"
        "99=$O>6T+r>AvdD)Q1k4jr24-fR2+mD@@Q&T{7g2Ya>N`9xYicz~T|kH&Q(2ye4Q53m0vp{>(A1%vrqFWNBKiRmf9h1#lEp-!;0o"
        "Wc^Qf%drR9lPmCJ18*N65c8h`U&PBxz*K`xL-|>?$GibK9Qn$J{{hZ~_{UF*Sm+S&eI77CQbHa?ZcM(;tR%K&{}nh5Y{-zCNc)jb"
        "0UwmBw%ZF#q9Ruoft|_n%%7JY;*bx+)l^3s;2)@;6@GKAE%2IX^GQ5zjAByl_-le|h<mg-kF<q#ZqV;&PG_)qZHNm_M;&=i<c<b^"
        "WE#k4M%t|vwl}|Uen7q;@1*5(D?|Rxw|5DC*02hQHM(>70AHpC3>Oh>nVpv|a1m+eK%5)ytDv~zb>c%eir0|8Jr&CTfKxpgvcS@p"
        "{a>N`a9?B(x9S`DMven14za=~@H~lK&VhpsZH5~;=4?lCWeD<9H`!a<JLc(T1QUKIkjH_1*`TKn%&!ghzZ;$J2W(E#=9>xd^Nn{H"
        "aYUa{3@i9;o-5(@svB|Rf+Mx?`Rrl1$St2nF>H4PyQe$xUy1ux_0Vl(ksrLuH_l<sBj(eIoypw#$v9-ndxVD=aM58cJw)y){f#y}"
        "2m3?!_CxJena@u|=8^MkSN|Xf)EV<+<WtsgUa^pEVq1VyQoIN_x8b}@uLAo}CFuwGNu6PJ&hv-J$;WMvn6t1Nfnnf`NQ|@PSeo*>"
        "?0L%TTA9%64~u1FnfRA$h8)_y9KGjWZZY@A?HJwL_1d2xKVT+%h-X{w%T!OQUn9ACX(HYXfioxjT!tILPX-a<&w_K^6az?TZ;2fM"
        "?r6Xd7$+tPVtX0mBbHY}e)1d~L_E0W@2Bz~Ku(Rs8tQix``?g5SQ=~Ok#79l$GCmaecLm@ANd!?TT(yu_I@ztJsKy>t#1(n?4z6h"
        "XOypG+#th6{N4>Y+{tKr?{~pro|ZoM<9gEqPfNMw*9NcuIXuDFyXc#UPq+O$=DW=tFh*RwfnO!I&I%z1XU^~Pca)3iFwWv}F?rAI"
        "@}6+alRG7GTO$nC^ZQEUCC6PuUBOqrjeIw^Z?sO}i?-JV+e_ph^Nd4olw*Dx6J^}S=3d<#?#LkroU@V&w_L-04fdaXmSSlx&y+Xd"
        "ewO0cBn<>7!|Vg)&^XrO9Jr`wsF0r_vZTj?n|dW9Y>9OOnW2Bt#tIxbaJIiVKl!M)3-I03?niwgKlYKt8s=>Wy!XkT_P`I9+$Yi)"
        "f#;s+xmQevnN0Fr&tT85EZ@rVFC(0DgPiqI^7+0||7bipzipGaM&(?Po<Xjk$J)Xd+?X!Vv;N_}lFFVU@-keHXf7D*B8L2F%5Y;z"
        "VhzJ7ki&el^^<rit;>|xsLbmwI6A^Fi24MmZJ^v#3AUHUGT^@kUv?AxLklt2>}0$VC+smdN9>rVB9BMz>j(c2^Rw7zR!>58KTJiQ"
        "I?t|{Q^=jaSc4HCK8VMx@|VCZoX3;Wd|1OM&-(|lP%(q+d(#)hP~@5c%iAi_A+BS-w?p3No*_SW&^iA`?Aw{gAmsg<!Y*r3cX1G$"
        "SO7H%L{^JT)V*LXe&9^Z3g5q(_n4c@vorWvzz>uw$o`x}&IR*9>BVoy_FUNBFgG|}^3tWsbH_s*eP}tam7maGNW)n-dl9E!kry(#"
        "tPYrDDSyEZ_uIn@&gBa}Ju8Us2tlu>U6ArvNfZ8^>GJQ9Eeb`9fOsIQI9^gTg7+{UA7lXP3gkyE@;G~3gGO;FaG{6YPK&Wdh2zhG"
        "hdC9%!;owGkJpHYd?G&vu>i4A;ZDMuinjC^&K&&RT51t{@LB>|16dsaCk&s(+}UBxamauNcrKE~+Qxk^>Zy9H%R0}$7$YM-)ZNZv"
        "JQ#~le>bBueTsZ;x<)KyL#{-AuCAEJ9C5QWht6|?#HR<T@cTj0VjSwSy`r@lcdSz)`pB{LQ2S_0)kMT-AB^uB3u}8Wg*dNhSzZNZ"
        "U~)_DF}-lUh3fb@#r)j?>lOySo#UwN5H~w1#GG1zwE_E{;8aonkY7<Z#r>wycJUAIYyPXBV0{sAXv6;S`k8^-5%zGhi-q3#SpPHF"
        "f!y5#Rz&V`I2R_vnW+vr8eix&aNURP9`cw2HskUBur}XZzR~~wRsRUySUK%QezV#G7j#s93x0#!-T^ZNKO)!G=D@KyEw^KomoASs"
        "uI<P<PeouY79(W85nmkx3uN25Ng}S_`0t7EFNZznI_9Q!f_?tpbY7=n4_wM$l;OoQ80Go}R~81~r}nL=OUb8(f_mhakVhE&j#KSL"
        "{^$v~&TXy@T)!%_3)=IL<G|thme=47+>Q=8H6=|h$-mKAAWyXv7<<^y4}RBMSx*FqBRBzqh0yl}7MC|-_mTthrAZ4h%gu={ZYA`^"
        "J;EOLG3I?Xr4G5m0SB_Z<+Xf(dsC<rpt+ci;~!@CE~ETNj(luB%Jna~E(|$k@V_)BHEsM}o`0l#lx3|UK8kKUJ{our&bjgWs1W0z"
        "qwXQE<uUt4@38{EY$(2wKZL(y7>UU3zPSL;JYXlN{~@~b1x|+YfvB?)>MX(MOZAR;b&I*n4C8l-X{VT9?qlF*)T7Sr{J`~vzohL%"
        ")PQkYp+5KP;tqDB3ZZsrSf|2kId0xQ9OWsV;1fwq5u`s*KQli{BIeDDho}P#5>Yq8IdGPTePE8`D|6qiKH3I2PvWm}orMN@`N8kF"
        "A;h8bxm!Zr@4$N?KHRrWCTh%n17}NgKV~+c+VE=s7xOh6z|zK$w{7<#?)$~DrE4eL&a2+6=5<Pgjx3@|)EfYn8|*O8)$%&qC+-7}"
        "2Pu}Y<-enRBF|e9d&_gy6epm~q!|0N7dYpGbri)6{h%Lf|HIlCkALqV^EXywKz($4`wClaTrgj`LmZw%{ULq-Z*D83A-8hqM;z1*"
        "^$TiNS-$d&XJLe*jzzgWL|qEh*6ORy!u(G6{)$?)#^kZ~fD=sZFX}tzooLNTf%Wht2IMt1L(T14!`fG3ljBh=_7OhF#Q0*)`83Lh"
        "BR@v@8Bved27%x|8J9(H(Z1t(KxJIJOY3tA3w;XIxlx|nn2UT<ZsYp@LS6B|S+V@7GOp1buyKs}y8);D#+?2Vcx>wHJy8!F2%q(t"
        "{S!6h`3C%WR6S$FCs0d2#EI+TChAciqFx<xqcnFZjp`eDE^n~soM)zX8~vREwZ04+Ab&FW&E|u?+jyNPqV5#22ayM;iOrg|lwc0R"
        "1a6JyMEE|CwOvOw{}3Y&u^z9};IbWqUr25$@WZ)oyB+#pzs2`=SFkNZZ5!5-4LL;2<$bY+ZKyYcoWg*+&=(IJ`)5?^TOsFDI3r9Y"
        "W1UH7L0!{;!B{;HUH=to$p#!1h+Yq@JsWDhfTJ6DPUMZXddb(XIzw&PRq!^du;<*LG7gY&R`h$f0mcpwZU^X^|Ea$O9^*BlgKY5H"
        "QHI}UP-9^DOXxir>VEYf%w=G`H;qFdBG)O4x+cSWLHre7c<eCn6*1!(Xbv}UD#86ae=uI-_(4|Gg2=hZ$Ne0>BaY=i^mpNmt&PN$"
        "%~}qTJ9Vm2jL*3AfkUg7EGDHjNOm@=Jx+x^tWxMrNLx{xjd2t6@6hi+{75zOBfQ3#@rSS{ngjhNw7#p%e~?o;JieHVgc`HqI%lZY"
        "A~?s;pQE~5AMNd#V=Y#PDe6*YJijy41h&4&`SRG7)@+nsGU6Dqp4_*!AM}IP9KW}P?;Yaz2jui=E&5&5mS7#lzSDjqM;&onI&fbn"
        "sH++F%|0AqZ(Wmf)B}%UtQAo+z-w0qKWMRdjp8?Q&C$L1XxkT+=&#9nohs#3N>^|@koy~I)Y%!a9uwf-iu7!jr;)C4Jfmwq=5~oq"
        "!+4+Ol{S$7x-12Ln7@^R<Hpr}4Y-l!9I<vH{wMtsyjh9-=L2)u%CtLNKA7+3@=R-8{C9%&BuA**AvWzks)0v)zLsj9QyX~8>(w}n"
        "xF8d3$nGD<rL5Pi;237;k@;d=ll>j@c-Z?^6_AIL^3{^%PbnX3>VLuS*M|NN<>V?OM;aOYtfkVZu|A)?$FhH5KTjMFlXEw-HS;Mn"
        "-xmZ=l>hmyLZ0)kUoiK9xSgEEi*xKm<`<UMik_wv`#9qNq(8_T-xOEW&4QgA^5f7eN96(X%elZR1n<SOzoHgy{t~`V#v1k0i|ZhZ"
        "AF)PA4IPo2xH)K-E{5nCiF#Gky1#-E*TL)|>xpK(aV}+H@m4s#BJumy>4o1J_cv+3MmG5kx_PRAmnQrC1F?_jZ=#rC9b&yiHSSF)"
        "pF)P81Abl%bzhAe%a`CvAL!}g?6gWgJkX^y^|adS$pdCiCs!{b4_Ggyz6dJ%8O2zYQs;E^0r4!RdNzOP1NFG~(ua2%9>~N9=y|L>"
        "$pgAk-P|@0>@x(#O3~A2%XzwHQAh03dUig_m3F4fA>h)Ie>|67O=@aSO5zv48WHK*`LgBY1QS1$hFxG^HBP0R+4t;ERkrg=cC|@l"
        "8LszcYui^**(fc)1=m!&pJcf7fb8|d;@^p1plh-?%-PM^Q6L4s_xv-uJ$e0{*uD{MQ*WD$zcRPH(978OObE_MwmZJPCoecDU-~`j"
        "(5ayt4eZY1KG*2?$Rv>2O6{}dZ`<ctwVuIVFV)xl!d@AuQ`P9{1;{PfQpa9lyOVfx_8GEovn15`+iH_+@0Y!etbphuuHX<SDjrsm"
        "hSMv5a5D62!M>DiuY0SN2Nxtg(IX>a5>mJB{`yO0pCKWyT4@Cek{rrQAxN>`!e_$Vi%;x+ylJBLddJr`HHdz<a3os#O?<dH?+}|h"
        "f19lN9z7De>O8GB3wEdb&eTi#J>(RWXwmdq2@+p9Eqy?jV|l(~g7}+m=WXBumg&14TS2z4$-WJ;L-W(NoX|a>=i?D9|KO)xul4ZQ"
        "!Ufu5?r_<8t_*E{tGQIg4~^{`(_}f&D!#p)(ptavu+Y1dm=61%v{v4W_3%JeiSpcZ-{?T93^`tJ@aW}c({MFYD?Ko3@k$&w^tOp&"
        "7;3n*m}1OhVrvzq&N^9Gak3nCzz_GL&y6$xo`dH<m!PyOv)t$xRA<d`-zZf|t8x*`h7znr!SBbvNc|=Ru}rTKvpY-ylO^By^XaJ;"
        "25wb)i<VQm2c@^SCcTE|V=5Q71(Qb5ch41r#7%}zS3vJ{FerDn9B1{K^wf$CblfS_77ECl8lAq1!4B)XiZ$2d_HExZlfUZ|>d)lz"
        "+vP$*9`sfSLjKfTxfg2I!k4DeQ4Q?_laP57dQ}h!8MVTQ@4@sUf5R8Mh37PxRQij*k{MF7>EX1W>WgkXQzps&@j-UXa3Me0+xFc?"
        "b+2#!J^gpG)43!bRYMAwGB?qxP0SOQ#PkpzE=qw?<s@;)ca*&HQFrh*pLp#Atl0DwT^qifsGHt3lWj;A6?sG-P$BR3eOz%vOk%iZ"
        "^Ps0N6pyV{YOiTTWU1Y(hkg5*>^2AbKs|Jcd}Bf(Yw6*#>ZxL|Jy7%w)j8FZqrf`(F@IaF<k5D+9!MlO{%&Kq^u{LV4@d7uy=K!3"
        "IQevT=<Enwj+-yMf-Q7AJv>vZ=3iRBCOc}ciHKzf-Ese`h0h9~Y@t#%>$1-H3d`qeJr~RPu0&IOu+=htHS)H2@(sD+N*88cGD}Vl"
        ">ttkiEk=1$ODa{=K%R(Pbm%CLb0tRKC<RYkwNcDxOb!$+swQ2KgY0O98-3vvu9LUUUQvnhmcn@p=GM?>)EP1Hmjb)t;<7lq&-Dtf"
        "Hh(YVBW#G4Zm3aZW<xueAK__FcV@*1h%w)fS%u%DEw&53J56@2oeO-%d7LRI;U3-h?jU@dMM>q2p7v1>jfSt_KrG*%72BQXzS#e>"
        "=6n;oZgrm-u(pkqcpq*C{Y%g)C5X#sa(4`Ij8P%LLVk*R4n1CFUe8K&hglO;aDme$k*~t>`}&s&?4)k|PUkqJi8j^&q>A{TMK}v!"
        "Lvr^q@{Q6lsS#I&o!f)uyG{DV2T+<(INk{?te3~@Ia*64;{b3lc4}w<a`3~+zXX8H#mL#l4+W)pk=JM(4m-7-Rp8pTQsq2^Nt@XS"
        "4GXiAxGQ-0Z4u2*a3tlVeU)5Br>0*i8-Y5Prq2(!Hq`F61C!<%a|O(L{FN>oFp<-qXZ`vN{wGc^ny_NZoSJ}%L1N+DxtrhtyQfqt"
        "9#^xI5%}|`fGZaz0bFHrNu)%eRz}<d4)%I>Gr<u1^Stp}aEFx?1uxi;bD23p&GOK1VXr-+^|3fpZ{C0c{-_KD)5<b))!Pd$A$~hc"
        "*v$=R`c;376Ej@d$uA==Aw$-3vNPFdbhWeGZZks^Fsc5V1BNY~nB5QAsu=-4;RXSq!+jR<7}KLv{64@dk7=)N>6eD9#xkZZTaH>p"
        "1ebglxT9sMHL#=oWJjIrV4_c2SnG{&IWd(gHV0*Lrx27O6z}23;69#;uA?$NoNnH73wzq?2dcE}=F}f^4xjnRg;JpvlM_7wMc1#9"
        "e*+Cx4rj0wMBemAzy)^Sgi^A(fYQ#=`tt?3HayGIVL2p#TI6uG@X%=wFt?u5x-sasrTAS7M(AhqH*f_Ex0g)kCUx98aRT8Of&10$"
        "2hQhQ)Mm-QC$i+7&sQyXhex+bQN)fBz%L?IYHOY0m2>F3kI~zl7&iVWCESV;x!$Uk@dNi`sE3gQQxx#DLlQexdjP>&)-44D)u;Ja"
        "2)SZJ48OUDK=I=U&s5Xq9RPG|#h}#S=cb!gZ-C!k4G85g0!{VwYC)=+w4sQLer8_x_F2HM_u_)#i!q(|fI2segh#sr4w>%$JHgRE"
        ")wjVc(&W$Tk#?E~w{02+iVvvlY^CK|hX<D7%)TsYll(0G8lEtNrVSXjtK?*Jg-e^IqnDu0vE@@yrT`<)Yc~<`&%#as`yaK%W&;u*"
        "W!>`&moC%GCdWuZaU_V|yUXeuL4bS8Qx-Q4I~x5Ega1NN&ONsrStJE9QhjDYK9z&?c3G}qM}tE%+C-OuIl76t+ZxRATl+TlAD;!F"
        "PSdKHSsx6_UFssh{_~v_hi9;(vF3AcMr1U7`(cXMCGcllG4g#V#oiOa>7vqhXlmr|2EgfFA+a-q9`bQosmbw#?nAz431TrRwtYmZ"
        "X}7pz*f)7WgglHb3K@ejK#xNn8wE&+e~UB&wcc+vu{%ToFUXX*Z<obpY8idy&d*`hFV)jpJbKM$$d2_HsYm9658G*?_;c=D4_$7k"
        "Ifq~SbD%^N$IH5=MYep?_?HsU7%Z5d8$8CvOB7hnVkd>n9t=0v9xm1a=?vN0x^UWsqL>{B#Z@gSF)-lXI!xo42XE7hDguNbRVCY<"
        "!93Mv9$h<Jf%BzI2`d;pgtHtXqeKf$bYKO+6klObN((=8m6_Jl${srl7d*6*omlG42XIf`q+f2pGi?qJ4TU^Z&juX*$^Ypbh;m4f"
        "^3_{F(Ocq6T;V9U%RPcqa;BBAqbpn}QH)rAid*P82}6XU+3(gFTXpKr{ca%;an|{FkPy9%?K7HNEm>5+1(eb$_y`DUTL%C?gW+m~"
        "qtx^Y#NSZMTLX3{&{o!n+I!AhSb<k;^cYUA$X%+z)QUZ37wrLSTdOg(%4FZt*edE7Sc=*WPqR1wQgtU+Rt!68P5$kC#J!TfM7n7^"
        ">3wdzmDO&tGoE0gwOfQjQHSc=61Z2ZnYkSj8+u`z8JG>zKCGu`@TE(f2y!u-T@VDPO>ls<EeIa%L4R!dL_=)q+6aoCTOj1|{>#JI"
        "AwDH`2he)0-0E2_^i;kI>2)}{NW?$xrOp}7bfQbmA(Sqg4{(qn57bx`ns)r=2CzVmo{FWW5gelSF|4``_q)Ue6L6W_H?44bHl@Ni"
        "hK(tPr3SyuPu2%0s+hPB@b&YV(`_yESw=Q%&=shj;j&fl?TdT)-yTi$<Yx_tcwtT2#TUKvqz{-f6<Y179H3KdDWCthVh^%;EZxl#"
        "B8f706<|tEB&t>bN=4^MWqcrFNy<q3!1)yN*-9`fSg#nTI%J;@SDyu*!zRvt?=>FAK3Cn`1}ZFb<4I?WkY~F4!F_v4mcxU)d~Z(L"
        "@D1_YTVC5I;WcCKHOamK7eIqzL#_&B03S}tvHwu@@md%Q@C!z9uz;oRzLT%>0qYV<-3*zmYT7S)jHaf&Wuq@Se3(a9)Jx=PuHC_<"
        "wYN)c@1S#z?IhEWK*TTL?3yULoxq=_i&)CN7wG9#?tw$u-`*sm4AC#>!Ms84R?Y(!pK57jNY=(h={2O;S5Phbb`L>U+O(Pn(tCPr"
        "w#aqbx*ry(!R0~yfQfD$Px-(m8bL%c63>}v6rpezYFIUhOCY&_a|kcBLqiQDttWSnE7yZd>+g;sJE9nEtiH_`(k7~ZEV(a{W9OrQ"
        "1Dl#!VS+)KhYrIoEZssRu^stF6bb?({@UP6+@}^8Cqc^YsFUD?N@azpfO4>#gOG3aIZqr=3Z!)#R9ZO?JHg`U7Lsv+r2{CbTldd?"
        "<^iXA(Wl27?7>=dl{Z(-^TzE)k+@npiLm}HQ^29%LpyX)DOAP;MsqNOa~fh(yK|F6;|a!F%boQJIidZR$__OSTj}kBHfDxiGkZN)"
        "<<jj1j(^EE<NXK4xaxY?fCI~OMyN32Q;#vnvNz<`{=i|GS{+|GihgY6_R#_@+-qkzV1g6V&Jo+ISI#Jskmjh3Yl2X2a6g9D&MqKG"
        "|KzpTK_cW(_n?4}Q!%-*_*7CIf1|eC?GBNi{B#@4Ni0`NHwx6Iz2Mdx^^0^m3IAQNZv%rKLGV3qy7)0h4o^tmWRGetNZCU?FFCd("
        "kh-0nVXJI8df#BLmwH8c3Mxo(SiATjR90ON4@!M*C5TW|>xVJh>f_Kl-3;R38W{{`ynTj82iV%nF=i{G%{&QDXi%iZU*sveS*N@p"
        ";CQP$qX4G<l6B4(vSW)w$4w{AJVY$@$D;Sv<q=qUvL-vuG%~~$B@j`XYI{csDWqo6W5A&%VZ!<A+AV9wQ!oXbZx9w4B-*_I{Ic{&"
        "`||TKw^9$AI83Qsr9CI(rkhD?AV2EVeaJAmHLJtJGtePaEal2SW9Dv?OpoxOobGl!M_HW8$-f{I2>;9BB+>e^n432)RZ*M9I{K_1"
        ")#h0%;?dJ{r}4x=xd^qCVX?tUEahH{LCu1U(F~0F$uHmvh^YxrJg_0V<D5ITYVsKZ=Bh;^)@DQWk)0P!$C+UHT-$1*ozYcW(Tr)<"
        "Q0)vP84pQ;4xB_kB$9Z8xXkZlMQ9I1vQAm8C2pQ1-CZO^8{y`rmekHah+Wjv|1jBLYRw$dYb%|EeSE8q`;v#3RQMp0pkKO_cZMrs"
        "z}~&U`BamRkyk?%axh7ju%pvNvph)frFV75Q|H9kU9v<+3CT#@#es8X8hK4mo3HxJ5>?bHOF9LoLsfZA(1zQhNmCYFMu%+qzTezO"
        "IAlZ_Xnu})nHPZsz|>D4Sz(+2%)KZ71>FeY^R)itkJ`>U4cxmQFB%yLh<PE!%Nf@!|0}<=PWX~~0hW9^Pfs!Czyitt??S;TkvG%7"
        "T`K`WyO!tprEV=9nI)%N^{C`4rbra^`N05J<)=MZ%ZrxfEx6F6aGhpENV<*4iMJ~7Vm`6gKywr0FzGiOm_2;sxM!)dp+tzdHvb{`"
        "UTYTt0YPF~4OyJ0TrDaP3ayBi4k%!t)B#4WwtqGQ<RG({X4siOo%{>uA~#iU1RW@s?*pvu^xHLS*d5~QAtOBmxYcroe3iC|Gw^1Y"
        "X&-e6!<AOT6qa^#mn!=D?7>r}L{I0h69e@_85VKKP~Jh}ALqQO;eM8K=>CZ9J$Ov`q&->N+k8XnkGM837I~R3<fhW-bm}3emqyv|"
        "DI{D5%3v9~z@-sK86#nQaVrgtgOYYJ50lK5d3eM93~YF1Awl$2JMNH)wcJ>9GlEFmZ99&4hV;!+RREK>J9+E5g2Y@LOAP<>+P@1|"
        "5X};}01zE4U!n%bT99OyC*Z`WnN<=l$Kqm%ZVE_Qvb{UE9UHrc_)=-sL*Cg^3kzLAvVsKcaOrU2<U;sfGYp`%x^61yw->RHDm}CR"
        "U})858<w9N9CGO-kQ^RRO~Opg5H1Hnr<Jgy`fFoCit!LSYY)XGYI?6kd$5QN;78Bv$-l%05%c_3Hw7cpx}dc6X8MNv$!a@`A@N3p"
        "d{%LR9dto1eokWJLon-uR3-WbwZvFqq0vx-@p_}#P&6K54-QP92ZHC5u5pBp(u-Kum!JSuCwszzE=8%cM`xxeF2!Zm;BD*CF%~6N"
        "KUBykszNJAV$7tJ1XukC4kexbgHXgc`mCsnrpnCBd5#PU-2-y9Y!PQ&h~*ugQ_--3+UvO3$U8wQeP#)Gz+Pqi4jbeuR}l(QF;8|="
        "2(bwy{c}QYU0oUs;TP#?<34<(`rG}@I3bq?HCbfUXJcJE_%;%7Y^l;pll*j>{HAb)wR#*nKM_u%?U5QU)aKTqhy^W&`-5)J8y~nQ"
        "*^}$zNkj!XyfW~kGZRZF;{C@xqa0}A7OReIsocQPtGmfghFZ4BG*51aDQ(TY_N>ro7BxjZKXKDpD_Q40Kr!;7F&jiRW#eOBv)%7B"
        "o`yId>`5CzSW%a5qC@E05znMugz5ZFk06OB|7Up;xvAK0pc*JvEf&JbLveQYW*4B7Q3y!CAXZj#trL5YTy2QNjYZ3{W73gqr`%ft"
        "7G+<zfi$a;AG{Qq61fO&BaUmCp)#3n)B##2kUEaJAgPs^C^jcY7Jlmgo}xC&argt!Lv!L^P+B)Pj8%9CP@iYb0%GS)BE=i@GUruq"
        "jpBvqoUod#Nz^(!;W5(FceesvunK=(VZz_NaFUr^yUDsE;Hs0k`fOM5HcMpz2NMb@`Y%CwoAk(jox6Q+W{?#r)7Z=rCz=Zda>xYy"
        "oK37yA%=PLL55aSKO<rd2yj|@(!?$=hp6pIx4DVj?gbLpL(ZsnV$>1>BN&(~H4<8NEicH(6>>i298vV5{lStdEw48iJHMyDmNne="
        "kf=Hevd2{sf?lRy&R-9vQ;K(Bm3>cY{ZSO^S&${ImwISsSa2pabPqUnWEwtDM^EWa#ga|b&2qQHXiDms`xwGyGizKd39)QnvxG_O"
        "ZG_Z??jP@fo{AOY0(d?+i3HiBq?;HSCiQXuqOnWAfI11TN~8M%_H8ZM02+xd6mwpkLD`53$az}wrrkz`ED+CKr>3469_qGcdxsJA"
        "YH@&0q-x&>$e>?V{qK`V#8(?%B+)J#ANfS}%t{hjMu3C*VRwdBGC>$?i7U!;HUHXUb*<W2SXnw~qbD$I_C{^I$qb7Px4p0w$7_HO"
        "NmM(4sxTsncN=}<SE{@xSQmRy&CW<~PF`_|$C%xXYy`}vJ?28Mr!`Ay7sk|@d@T+3`Znp~L~Pa9g2K@5XY&4OP{b6Q1%v}y-<Y+B"
        "S&{Rc*9p;@;40>Y1%*L;)^}kEl5DYDfCk_7h5rF6`66GuC)Q2|(Q=Lve|q5>Og3?=wq-BUYq94F#w-cHxHb~BTm`EuJ8vvg@J>Mv"
        "_Mk{Vvk<*z=qjy1cF{EwvF62%A)>UiD!2+SbFo0k<u}<K9;6ihC9L^_K^L?+&j_d`QJIzTMjKDAA$S-0on#<8>c84LfxIbc6<`6~"
        "B{wN_=O(~jtFVc=wlHI?KD%^UC6rbR8qDnyf#rrvapL{IHRdSog)JDF&7sp0QJSjiEM}6<5%IyZ2tDBXq(I)RcAow=1<$lr-0+Mr"
        "e3rzBLx8**4y!h^csm16Yfbx&h8r(Gq7Rt$OL{YP;n8>D0ZWvnDB(w+)!sVtVv#nEy$o|;`og;aj96S^$KwhAZmVu%ps4m)h5P}D"
        "-m}hrkE`iStT2{tTgb|HU&#N^Kw8=eSX9Y7>IyjRI1du!U8KnP2nhO}CxFSlA_^Vw!9SX%bV&7Q9}jDbUTVmbsRsS&5yKTx=t38T"
        "ER$#Gg5M71Wc?TA!0_pYu(C|0Uh%wUny;nA+aTjS;nmNqW;+N!aDl)NjY2qy7ZAong1n2-o6UC-)RYkD9(Yy_wkk}y6&r40e)uk3"
        "D1jZmG!{;;-F&bl#Orh<Wp$o&Wl}YL^YX$$ooDuT3OU!%shsmD4Q`(Wq<)2^NHKmqNXfOHey~RE2R-Aj<pHiZiTQ*FYiaE@=nB;5"
        "4Q*mnb;t?1rta9CKmohB2HP7fC8*{mSlQ{e4puvA^Cgz}8%n+D(T=Ls2C9V*X4xo>kkOvSrxX@R{oEFHx0R2jkCx&(U%a&Z{HcYE"
        "W+FA~r6L!4*pVaQoY1PX<U?LzE_Ah99^iZ4Qo<t^wTuE~C9I|CviOt%+BFs@{aF!rsBz(wyR~u<Sw+Qx%)>B4Kj4MpLvgw7?z{t7"
        "u}j$*5V^+LGtwXUrQQL!PFl94v?BlG1+}P5fK?L_J4*5VGg_!)1G_RO;S0uQ^@ABmmPE^Ir^2eRywSKv_x!KS7}_B%*?!e__6Dom"
        "nhV(8>=Cc}8K=+ODA5zW8}+e3YKd4e|A(4EmK`f+w0wYaHRZ2*)**h=oGaFxx{oedh$HcN`Sd`w*t$`Rh+p@X09OLdZ&+lc7DW8J"
        "z`?g^y14}FvQupZlD4aPTJaPk1q-Z@l6v$?iFhTMoW<sP@3f;_wfPaee@C4-Ed-l2t$Tphl~Ae{P+)Q>iQC<b9VOOATql2_3SL=V"
        "<bT}lQt~SKql&htAQsrA%&_jMeG}+jqJf;pUVsM0biEp^e<jC3F8Git5%q5hFDDwJT~BV;AB0kBYkdXNXda;%Xhocn2Jw$-hXvI9"
        "3`*NlPL)L;^A<X{(pgL*79<Lnnm$MNYvWg(uNvC+CVw|JYP}X(8Il%S!Hca1dgkcx3_EqM+puP+Ghf(6ba{iZ6VdxXk{ze-ZiKvl"
        "Hlhk-wh2KOk}Ni`n8#YKL}`OL`Db&Vl|@@Q6m{#5Sp|GzdOB)4Zvq)AN8~8JqQRfHl+K{3CH+;;&qxPqtl*4~GA>Q1I$AB&_YJqo"
        "R9Qhfw+9BRsUM)BmURJ7T<<?cmRLGgP4MuA?das^FVyeUPe}Aq>S)qd*ih&`JEcJxRT-$KOuc18vYTj@x4Nz8&`oro^wB{?Ia5z$"
        "5vKpvP_s}ww+Nxf0GI+%n(Fkk5JM~J@M*!*mJZK}OS*f|%53Rl?n5nEAsB`3@+Fvwj-6eCCFD=?@>L+AYV#3UY}XXDy^=L8mO7b-"
        "V9wQf$Zs#O$Y!fmyzhfkh$04*DyPDJCiiDeYuSczC`T!be8>pw<RnPO*}j(LSoZg~bm#T{tm<ehIyp5z<jK^czC&Lq)p{xUZ!YSQ"
        "EQ7ag$eY1U2|7bbH5OW>+3CS+wkZrhtN!)QP0gX4R~nF4@y2g}JswJwFLr`eVd-fDW!l-$&Nmmu%Zt|nlfy+aub>0T|GkHf(d<yB"
        "Yx5*JH4a4w7ucx@5AuhMXAyfyUWFN}0^ue8^GyqduFC7gIHBQ{s7U~9mr+PUpcgkAa#Cy{SCAfTy$(cvPE%~4D(8t4dzkel&UKL>"
        "oHSJL3d$6nJEsJK$aBxXR)T^Lba1XKJNq#%g3-(rR1C;bQsJvFm2pDbt0iU(dtGLg_7EZ5;`a#~jP)5B)v}-LcnCN2BKWKqfdMl^"
        "UYDTGmua6M51W&)FBZ({J+L8?usmORVv3%`=yMQ%%Zt1X<jpL#q|!SubDNjuGg65Td{=LQE(kouYDOFXfX@)*5Q{2N!>ipl5|Uo-"
        "G#J>V=WBzZ;_16oA&YHi-+76Ah+Y^SYVcBJx*(HayUJoC5gAXLQ&dD7?c*xK+($`_kO*+Y#RvfUp>2)wW)QJFNL;_5$eW(2{^H<g"
        "kPy?54AFw2FAM<nYCP?EB5^3(b-No9;04)UW#pzfzcVOYktry!p&!p1wB(bWiG33F=^NHa3oHKfE@Y=;MTD#c!&^7#cGWd<cA2NX"
        "IQ>i@fkIs9Qv^_~gO5$|Dd%V$y4gEYO0ZRDwT7@Fi$XO{T1>N+5v!h|d%fwc2uu9s;DtpGX3jzcrgMQmf1?$XE@p!83rYd#4=POl"
        "n?o)q8fuI9UVGC(J{&7Rka~vQH$$cDd(j}Jqb3~LQ3_;w#L9$O*&0X;Y}}Aq7sejz7Y!Z1HR+QIY*m?keI&`O$v?}*n5pW_nW(r4"
        "l4jg+lVJZ`_T{ua0a>M%ThKXNoBOY)bJlRa8@rrK_8pg0rG78$+ro~qK+ErdIURnyC-!{cLzeo&`9K3iBljUZm~E7nRxZ-&+C*g$"
        "B@eAy(Nt-g^YseYucZ{mAH@D?yj>ubtl6dr$D9w>Io8ozR-)j{H5$yyn>B?V3=tDU3|$J-t5lktB$Mlq?DcD$CG~Ly#c5Mv2f6yP"
        "z=2JTqh?@J%Pe(y8U2t+kz)5Xju+10>sxb%#fq2oSu2<s%JaFBkNWh?L_D}GAo(~wn>7T|v}9DIi5^4k6`Da3*I$9`(GPXih#u+p"
        "{e&YAW{kh)^vsP_*A6los8FCq+@U8WHm0=GYs5-5hDgF(G{06@Bcs}|@elt>0zz+;L)Jwu6b3?2JykdMkEmd+I917F47@qtQw=I1"
        ")Tp|Tk0{WZZ#tUG;WaY5Z8=VaG*C%qswIO(1Hw0*ej8%7)~a8iB-(QFGfE(78!T@ha_`tWxzrZs22Hel@mf)v7l)kC-*@i*l7Kxp"
        "4P7xG2H7$Kf>{~@Dof8T<iwlR4GNLdg=P7s226b{zjO%8Pj3n8Zpp@*(hWMd@|BlflpGu5R{iq9zEu4NVFy9iV8z;zS=V?!I-O-u"
        "L@^Qr+sW5`344$&a6ZL$a#wOpM-|N+`O!zZ20}8cwKS%L7cWY2=e?*ojh;ZT&M)r8c!06n_-GvJwn>}0$8AW_t2<Mq=+#T_Vm0@)"
        "-%Uk9V6|L~+F_lWC=%Eg2&F<Nc0b^=knkF8NHU9^*GK_pBSfqll_0ZEkFW4Dp)FpSg#TqwUsaj)tOfUOs~hWq%&8R7{yDZ)MYNp3"
        "#^2;vd0{!8qK5sb!+(1QuEy3vv&DEWXU*KaWGAL2JDmApr45YzTCXH*%`?+GbY&7XGbA&{(6^X=yHPXH^a&Seoo3cT`Sc=Vw8_9m"
        "L{`wwup`m*+vETt+`Ou=ALH~h*+IMVqt34XUvO6?NZ^^?NfKgNE?B!5twtrWOpd&Z8zZ}48wT{(lUKU*>xej*w;EDF`=bO7roHCr"
        ">54hZopf`s)^JJO)ECJ`$)^1agDAJXdeLfO($1{#gIX8A{mo)CsXPUC#IYp_Uu<au371?BC*QCcH8QiD5j_Q6;T-Yc(cK=?xkE82"
        "Z*v$D@d_)4V80xs`;pj0jnOlVMkSX<Q15ujdM0$iW^E{}7cRPP5y(h!DEgU{WV1lLGx-8by^piUc6S=3qt@72M{tN1Vs&74(I40Z"
        "FD4cY`eXmM7esD5=cv=GbMl!I>ql38GP26^Sr5@}CGA+l8q<;k=dZPW8|%LJ0+5wfodK+2_tZk=f&l%v7XwIcawGMl+9K<Wi8nsy"
        "hX%N98V5dBRcf9hT8p?5q9$#t<s98kUUf5JR11%t6LTY+o@R<JMwwUj4|E3cCEjDybQG1CA(W0@BW4+F)-aBtJ7=N7tfiKphG_~H"
        "5x%U-ujsYfvX-m?-TG<rYatMRYu!O*F6G?CVk?5lOSA`t=j*K)xl=6yOpxoj(O@3Ked`#)l~T)dl*A$D`|nN_0z2nGQ!R+ot0_gr"
        "XO8fk#1OS9e`?Bc(K|H{%>w1^1&rp<x%E|VW`qYE7DhJ88QG)JJ{&z!v6L%gBQg(d#0&K@5^F93F%;w3VR>#As-5-~EOlnZ<C=vC"
        "=`$(b#5hf1^5U5ka`f(P6e{{Z9RokKIz#P}6nF|-x}1^L${r9_ko&oYMTmm{tVwtCMTR35tvFBBqUHLW?8#X`s5%5wkWf+hES_-T"
        "L1gcLMON|P;aHnw@(vyVWC9ZU!uYAqeV=I+h^#K>@sHdF3J(Ojty;~tU}2*}!y6abcra1LyOawDhHo57x#Cj+cvJEj{etG00=BBQ"
        "=i^iWC3=XCMA;523}5ob6LO&56R}ms3jBhzO4Q2eMfCB&vZaAbGoe?c9_D&LXyx1FPPs4fhJp+`!)%2YD81le&p3QzZfLXrO~Hi@"
        "$POdQyvU(jB_$#D&UA$f?Pj@%0XHAf<LM@GDN=u--3U?%Gm#XFnSxo+7`4ai6Hm`p>}U=qZQmWD-V);_%mt&H3_V>0g~x^m4847?"
        "NpHazizuG%D2Yk6G4T`A6HPj&>8P~9<^$vg>PTXNG*XCQcUA<1n+~>h{$45hh|IQ5072uFH7d~(awm=c^Mzl~bqsLR?TOETkoU`_"
        "p_;Cs8RiDWC9|ahLnLT;ssF~9$#7%F1q|%5A#Lcq8am!+mY?Li(78hIu)`&YlooxxccR&U8lx|&gip|-y?wUfK@CPSVOeYroMT-C"
        "gi7WD3|HN#*I^Ki8czCPE}GBIzUb0c*%TximjtrqaJ25!N42y%a4efiyZ(#bOzzoSsloDj``a1|L+5ob^Gw(9gE@%@wFG-Z3B5+}"
        "u$=>entxFmw;j#EgHd@yg=DP5XQp;>iIAf5{K_#z-(e;rskErRvl6(ctNH?3*r{J~qK{_WG_z(@iWUQvJT21T_X%fsX{<q?QdGTU"
        "!<?*r^j5<KPP!`!-=?EHhTq=3Nu8y0pLOz_E}Q{%WKF6&jD?z+dB-b93XS-meF<nie@lE&9Sz6wIq(!i<5fgIL$e5a+AUCetwm);"
        "z#gY@_iKg7L26L5qDLCSu(3z&SqqruMyG&7M|>{7B~I-P%h{?>14!N$7IV!K6o_M17_5@G{*5SFO=uw)>z=kx+Iy5Xwicr8cCie`"
        "rJPp~7bWesn0!3vuA7VQ4nY(~o9TTkx_~D?>J=c{kzhU;bfS{zT^BxBW99k`WNCAXxL8lhs*k~EC3l(SH7WQRIsssQqT5Ix8?ir3"
        "@8CT{Jr?p4Lu_w8B1@WGM*b&fr1_9VuwaND8_%+sS8$9QKG%?P(U-h|i65C8OWpL2S?oz4Vh56?TfCu=e2*P0fLI%HV3mjMA(rMa"
        "-PYx4eVM<OC%9Udey|`TI-8mHK*z7%vB)M$&s`je3cTAEXFDo>yG#Mq<kMcaK}&wLkdOWw1{NxZ0O#+l)hcmCG*$Z5NVoM0-QlDH"
        "+Hv1CX%(DDjq@XB?r>p2KBL_DFjAUpQ@=Wth!N;v^AQ_ECxDV}N>MkcI&h|^vvW6H0S#k65yV;o#*PGC>e>1k&1tl6xSU55v3McP"
        "v!UX%63E-1W2@nhvY{Cc%0X_WyXOkG%RnQOH`(MgHybrMf50S;pGp4{iiu#~1UqfrTcV4=M!p0*h4p6-4PLx;@@+TJvTdz;oOu<M"
        "Gds#LzmUbhIdbq;_M{4)LNPAZQy7Pfxe$f?9=2fATe*!s0>`t_rabNS2_w-JlPbL!|G{bv=|nwy|8HJmkdoJ;Cit!Sys}ivvUv4x"
        "n~i%s6P&{&*&h+3OT8Zo7N=y1c;;NsN`fvF29ymu8np>!r2y1hpmQheUSk3K;b)GVs#AeG97c||1*cIDNn*Raxt0!3Yk#n{s4#ur"
        "wxREPqd1r;E>vzfN*f9?l*sGxGoFtX5U#1RVtKk%i#w|_7^Xv9ihI1o;kP7qHj(hkot6_`L+~JNP`8QUYOM>_7Nr-HC8~@`XDFCn"
        "lWO<f@kABv9jjorR^8q?W5&2>={%}vR|@1*SH`5bV{j5ba<XwmA<Kq!kgKM&(gSDNVwOkIO;PV69bPRQz4MBwqSFWdD^l7~guFWm"
        "n$9+{(Qi5Voj@aVZRQ)6B4LFriMfR@U8ITN@C6ndezBYcT`K|eY6Uxx45bilD2945W3(YsvAOZK+cun)8YVT~>Xw=SMoj0mdmdrF"
        "2wNIW%ZCD>eD67L?|}?p8g9=Z{-@OPPGUY%JH;rcklu?HCDHKB`*?Q_DA$sKgIgl2%oI`4KC=;+4LM5hJeq7pC)9F)9x4XxXdwNC"
        "@RG!h1T>~NL3scE;SI*AX2Y<gVK7ywIYx<vuAJwiDJ<*gatq5R(6ypZBC!_&p)mT4N^g}RYsf4)8kC!!K@d6UT*%V;v<}6Ixpy8&"
        "vV}<W(g}fyNKmxAbc>EZ>~v9S9wr8|`(bdHVIWX>kt6D><U`pBxnBIyMdL`%wQ;Dp(N9wmsLAEb5Cf+}Xb+KU+vj99@0)_5CC>qz"
        "+Q8HwlJvt%LMR&nGk<e$l}k}+;N0UsQ~4<xqI6y&M%?aMt&fe!*wi>}DKeKQ`730{bz0=FPhZEvsBKnx9^{#ldCdBdsZbQ%^ea4V"
        "W!=!RsJnTLK?>J7HcM1`Z!Q?ulfdST1EVH=1QU0=`gi13BFbT>O<xhC8Hu$#N;?~o&^hHpHR+UtX)j0^L$bF%dZx(_gRR3Y_>Z$!"
        "kIFl=3P8yvixm@_8Pa6_6~sXHGaCFlw;D0w`Mo}17nZ!x<59am5TC@o>m{|y1O0pn{LTUzH7nKXjCFSQWS8*e)Lr2R{bHmgn^YL$"
        "-Y=od=PgyUeB2Xx5!0i5`wR5U*>gl*^TVsgWqoK=k|M8w)U0QuP<1rvl0~B2zz`F}g{CGtY`PgD)%tQbARLQk`)`OHF6LSX!}TC%"
        "dhubzhEH@s)c3}#|9GldQ&y(@h8Y9t>BM7NUSio>8<A@(lpESnJ(TaLni*5gVMo)#t3_0;6_E`lV0x8v(Rys^2d~2KQGz*gLN>&w"
        "gH^svd-Dpasr;TQ`3N5Gc<~FtNKT~`qYhY(yxHswHt~Jn6AK<|(xA(9Tjhztx4!rd17c2wa>Bv=(`wbTc1sqqWGd#(49SaMg7e<d"
        "q3CoI&yzO(hytyJ0XV*Ss&B0k9x&mvpNVRc4dK<o>Tw?uKQU^Axf!Dwto9C7Gbv&PJ0Bb80)sS$w;8*7+*WfOHAJy0#Nn4S{Br+*"
        "Q7cU#M?nmooQ9lOGuT8!OJ`UFWvNF?%yrM_yrF~5B~Wl?!q6RsV{NVkXf^_M+KRYZ;m^d>R9nXpcB}2=jpnvCCgmp^jj&V95oKUP"
        "7fF;XBY_i7UbF_9;m}+=1xvTe!<N!bw4U5fyK^hD<&B2P`}w{4nW7}_Kju}~c(p_e>mK)X*51GbFJiA!F5?~DfW0OQ4K~0M1e$L?"
        "MZfcD%9GGiSMC1_Dp_gRbQQ)qD1Huu-3}y{nPEYbzQ1e>!ExDJ%m)WngyS}eRo(@VK&l_Bel*WPDq&p40A%LaS`^RQ%klum?!2zG"
        "3$VI(b!$ejHm7usEKDlAsaBk#2Iq$BnFf>Y_OHpmz=c<uG!A_<_<0iuVp?v619OYiti-^9l8Oud_y@S0?rdX)m$N!bmBq*W5|9OI"
        "MzPDJ`3ul}wbk0ZM`lib>mn%DY*A@$FOmgzcYNhutFWqt7Z$Mb62Dgl#DJ$CIrJ<r4pG#H(4b#GvA=Qn9S$vmS>yYv%32s~-PD%l"
        "&+<`q(+s`yhgfB#HxIWi!c6fzTl_wN?S0H!9LGI0!YpvSUNh~NAMkV5JXQh-NfVbLA$mWDbNsUsl}aVlQw-TyK5K%8BC>64L4Sh7"
        "SBoJluRmA-MSt+Slv{s;Rh2ojRn!b_Cx39f>o7;t8CB`*mMk1oR#iW_oBn75H&$Lni}I|Es)1P9ES-~;Yx`pcYqR`z_5{vhqck3x"
        "PE3$XsyEChw<A#>va{zfpn1@e7Rx1_-b+CIm2$CkMjigK4~1ZBHL<rS<W9W9-$}6#tn-AA(mgHu(Tu{sDvq9&VSF1Aiqc%nU@+A="
        "l)4yZn{<!;m(?EAm`Tyy0KJ)BLGk~iZrmym337rUkwft-hB|pZIMYhx6N%mFAQ5jA`3&12Lpip^(9=mjg|4zg_N-Y6tS-;nxM-A6"
        "keJ`N9uGF)C@oto6*m@La&o|;Hd=<I&kYp+VtVIdNlB#xB(C$RcDX>GYd#I6#(9X@3~NZ=4EgPN-iqRiT6&LXS>Hq=K08CGSX;U;"
        "#;R#|AFEMUHXqNz_KmoYa*P6ctN|<^MgyZfytKhdcilyep>~oiM_<4+VDieokG_yzGu3*%5sg=Nut4uDoi|KNbnRrxw<Z3@f%0r!"
        "ocKPV&KF$Zt5)U$o5EDq6vixt!Ui?)+9Eaqhz%`~eqtBqWZj6GiMcB(vq;QIs4+Ad4DnnM2qu`j>On#bVtYpwH<RO99@VnN_=6!N"
        "luuf)<S(h;jDFdqT87vM_TZy|hooTTu`w`gI_s*p#1L^sU%-!yOpUZ#c=&@m9+DQcDy-_n*pwL`U!ZBxO=@SQ819V&Oegi5SmnQ%"
        "JellZ1pW{_1R)z?SInbO(H#%R^Gi3t6a#&>;DzD}fl^Y*>z;<<<y1_=@<TIn1$88aHg+T?>Zt#8XUH?*4wXWy1h*06)b8l2R!NLz"
        "Ln`@rJrbn6d7lLP)uQQLOil_UKDApl<)lqn=8gqJ#MpgA=}E{60%dhtf2V(!k!W^wcOq`oGrb=Tm~~<?`j1b!W{S>ISe%?+!>{jT"
        "b5qaPyp_5+B(iVZxv|Syi4lc7Q=B9?Mfr4%We64bHj&<k;1Adke$Js>c!&Qmb=Yj25N=_UHE2g^_a~?A-P6D<gkT1TK1x0%J}pL>"
        "uE7XBM52nw^-7c*tJPLap|I*rHy*m}BQbFB|D8nJdgkJot30p$WE3GU!M#5`-hRNX%QwO<dec4_xgaE~-*ds@@DWdJeA_9=pfY>L"
        "OWvqvIX{s(_L^)4t5i6rcGAyq$cLe`Ti^psgLO7i=imOQjZ3LU!@a!*84PW)bp+>dkFg?Zo>V`3u_2=Niv$n5?Oc#?8z^J+{(l;X"
        "1eJfL@EbcDPDCkW-%dw4)_+h&vqVhUDQ3;AgQM3D9ltr&-x!GQC>_V8)1ljZfDf^6BsydhbLhzU$=CXbA3&+uuov!-p}~t>cl9^W"
        "$8#rj;aqoHbv*xI^eaq@zX(o!A_;&gBL6nWj>Msr00PhKw3+;4X-PIF`%eN5UUi;c`21@rpDi{2(vBHgto1mZ`l-kn$zF&*7d4Cv"
        "tk9%sjN{@3fwut5E>4@oK8Rnh;y=bPY}HT|_7py=bVQM~<|tUdL&E<AX7(&Ld{#32=85R-d!$`3ntj&usy$l%dE$;=SCg<fY54OA"
        "mf=U^-Xy(8d@cVoULsW7H@%=H^rw&mUfMmRZ_K+A#i{rukc!7lQ~|f1FvLYRJ&p#ydZHkZxTk(JmXJ+19)5D1cqadZ-4N2{2fOv1"
        "bNp)}@XlMr7^aRBfTYOM+VfWouQ^bbfYx;q!zF$TYj&+290{wuVOAKCs%jo<Pbl58iJQU<6p3Z#sOW0~HStK!PHSaiws5FiMz#CA"
        "1w$>OKwBB2`s@%d;n!UjSE<_K$dD!UpK|hdG5YzDbAm}ubJ5Lsy;vG~!AxF@JZ;5i_AvY=ns}?(cNSt>=cIox(5O27R{S*NQdK@;"
        "K$-acg~-xb)gILQ`<OEdf<O_xzw@)L$CH;A<HB7W%<JAF-GF!@J9jXrURhnz4$@xvG|n%I_(>VH`FRT_IN|+Sbh<t(wZ*#V1S3}o"
        "22%}8$?yF}%v|Inyy;;n&yzO(2?=$Lnw54<i@%7u>h&`m<LdkUSz+Cv8d_N5Vy^yd_d-T_%rsCsca>Lwv)-2lFlKbRv2_?FyEWly"
        "mD0W7?<QqF>j)XXG;oq&CidFfx!4vRv}QB<*}b5{(=HFZ6oCHbNxZ@BB{#=@afDWQIf;o)RHoS~7xX`6q{pImg^y!kqk-$q8-FB0"
        "*#zim&Dq7m!LQoyl_t_r1f?}lcRL`V(agmP2+1L>vV$K2mFSOp_98^cVSqyBFDGwnA(Cj=WSyRk@}!A?P+RZ;v&00<-t4!0u(8KP"
        "pQZj-5SABZ)@hs<D;M$lq+CQjpS8`za!T(YI%)h8O^xSQRH|72LKz#FfDMC8kYqz$=LOsc0nX-egb!l0<gF9W+A+`9i5@lnvn_NS"
        "-J=`z%jn4hb71j2gsITk+@5@Y&ak#&N+K|t1Z_m`8IVf3SNjbd$x;uWl^EF3@VeW=+XreAyW&SVKE4e*s{NjdUXfw;%m!;g<>Yn3"
        "kraHs3td4oy~EE*7Lj?}J2=arOt<EUu4O+?$;S$~GaR#M<{9?BoQ_g86TjH=|C&0pHAR_b3!m?sQpN&Ai%~%ImqAM{%0@*SeeC+K"
        "eUoHHM4tChmXI04TJPG|`ilzm(!9ay@2q{L2Z~(S{Vk>bRAfsUY^BifI2C>~@iH7VfHwTD+v^tHH`RwzU6mJ1ewdU~CQ8^xgc!v_"
        "ipIdN>iytql(KMME9f{VUby5u?8`Z(2_-+1yZcQdsP5d8I^9cNauqF%J(spDdXKIgvsAEHU@gKwh`V`fcb#}b{>H>P`9eGAJ`C3O"
        "#hUvh_-{undUfXg*M6b{k}rkIU=*NkjJ+qO9&XZD9A7=&W}C@IMC7om&FfHJINVH^9r-?VvHM_82xFRGXo}PQ^rRDtm2Yfcj6;;u"
        "T7PXG=*r3en@O%&VN785`0}iid#z~Fh?W}8Cd5aq$g-41RCOiYKO2t9Q*`CBoC-1mpYF#3eZf4D)9gQmo~kR7`@)y71oJDDGGK3?"
        ">W-gpz%fg2m<%*r;^=&=tlo~nx_?Ch!{|2Vlald0tyeAX^oEi=bX4(W-G}!SEr42>=Bf!2q%>^IR@PFZHr&;og80G4T598w$qlqC"
        "<CkS+PE6wR!=9Yo%8PV^Ae0b(K<-0^$(-*{E{|gxz$F+8%?R_r)G9&qOn6df4lV)W@)RAVcueOEUt{9m7cC5#FFt%yHhvbuYH@wI"
        "YlDPFJi=)Fq-x07=|Um75WF<TjnE?t1D=-C)e-|bo5?@-o0gB9K*#Q^F5dYTpQ-LX`q(I}UaBoeu=U8^yaY8!kcN_AisB@uxT%&B"
        "rnLU*0sHONFAM8~y?D{b*2>TMer^<(yHyK<j7zJYny7$}y&H~biubFpc0~j5UjF9z_>7YXsn}+vN2{Xqac||$H=3v>|55|b5F?85"
        "8I5O|cE?cZq9M}5#cQmNl4rOAVyqlY@50BmOlPNye3|i+UcKB7Xsa0IPswzoKWUGia?mjMee_%#&JL98=P%++#-D9TOTiL{ve{AK"
        "ns|XR`Q4QG@Tr#zh%1J>@gat?Ls4)1EijF1XxJ~-n?OO_C(iZprlrR4>|}LsJi(#de7xM2_F30VeA}wOnY^Ugpx%ZL_=POBm@e_5"
        "CJ6RO9vhC%j3#C$3guvX^lwRFypFJMgv9}iU+lIo*#2+(RQJEHv`sprF5qBX`0joDfBqP|5Oca#N@u)aG~xf{H6LGuO#W?VL|f{T"
        "2kmk&aYSi1%34JOQBdrcHCpD>_I8E2SW~(xHUd|#vjV9+MpSs1&2nTwq(tvftIvfI-aAPnV^ZXguKnP<P*pzg#dz2zeI=8h2scA7"
        "-7)E<-TtN-&Adf9sTxMe1X_d>Hhl9Jg$4R-l>%o@?fRsnT|ot4gG%$$j>DE&ER|{4xFIahO7FcPD37JkVmgwmtVPV0QPif@6E?Ej"
        "-VL<;ET*t@5{&=}xU~m28H~~fg^#GXp?%&52?dH>gO0E%9AzkOjPgsGP974P1vI^zNNL0~I+3Q%+DB!!`KhBH@MNDn9O*nJXSb2!"
        "yo7~moE`_8k{SUXIy64<-v(UorkXG|gH0*U?gnReKZb$&H)e7ZBRB0Dv%JF;YnQl%ZC`abl>&Fh79lI`4FpF%WfO1kE%}+AU7L0v"
        "Gh_^mbd`o=+L2g34)=Cc^dc~Rtlzk99l+KG%87=8_SwtU)(q>a>BFOVOrzlBWe$JJMcgL`zuFDe%6k=Co;qz@l*EVIXSAjRB|P_t"
        "GudA$D#_J4r=jX88pRb{+Aw+YLx{zkbkltC4`ZB$3%QgiNUjt}@f&uu%jxrwuC@;KA&2|qr9ClDGLHBXfT^E{3dO;_=0bx7-|&`r"
        "KL??6Ft%M#wE*K`XBBTR$Nk(>?;P1n8aL8HOwu^3MT)u0u9B=%8L0n8k*6SJh_ZEdMx82)g}-6iZP@|SoU0u}5LQ>k3s<w{ar;~V"
        "9Xu<(+vp$#d4zBDR#f~4<=x?QpWb2Xd(pk>Mcy$|Q4K$Jx9g~`N}Cuv<cOoFg>Jn|PT0aJxsCeKp<O04@XjgK3z7fBFX)U~b3Ti7"
        "5Hwl9#TjdIC61qjOcd4n=xSDy=nXpj`F68HfN58xhC?FUKEZ*ptA;r)yT6QBze>K)KMB>aG+;gKy(ayFJJ<<3tOADH*#ea{lWyJg"
        "J^epM0HB7_EiaTp8{Q8>hr(1;6AXK1n8n%6hH+r3<iVZtOA1G#(TA%uj*hl35p`({C3Vq{!=8zuPqTZ}>uAX`_Vc(VFvwkGM~&mN"
        "^rw}E*<zur6sJSis~0KbU~$3{M@?=hQ6B!&6UIqKVJ=GD(Zu^N@MUQI9WLbc^Z~yrc1diYMHpAw8Q22)r6xdvhOW1Peu1lvo#Y3d"
        "FpHD#O@eizG2^ohwxqG@p2v=J0bK;KN9=A4-!#RUd~FUmOY_p8Mb;6Bpt!iN9^3Na6l=TFp8L&43%Wa5udw0RRe>a5(+#JSi3Ood"
        "$iUy*(dI22$9l$Msylw$)9!i3$hn=Te$$vc{!^m1b+X|wgfSK8n=b{q=fUU!G(3Fl$vT&Ye!Nl@p`J}Dsp-xu8?7EnW1<UdX=GGe"
        "nx@9r(<~R;RBI2zgzb#)+W6HL^>&6?K4JW4E2}fa^H%w%C|9MFA07$FpB=x8NdN>OXeN4iP495JjLYtGOTV4pnb2_+<#O^H*%V%F"
        "FE#mMK_n83b;J0$KrffL_VSN?_`-ur$^Y7tn1`oz4!6uH@<kTo=xQ!`-tIVVVp+39!!ka;LCDf)A>{UrV7EN>sKRe^6t)dL8{E!C"
        "JzNr_mbxgvl+Z5vn7SMqE{@S$(F<;8yMBpi$Pr1Nn6*5Sxse7v`+O7NBFA9*ItI=H<Ec7P=e#KY=jx*-%k?{;_-~te?1|;@P?*KL"
        "WClVOMy?Pi#c&9niXO2Xthy!J`nBM+KmI!?P9Dxw-6*us`FIf;XCcU#Iw;h$leYv=P)@kZsbk$TVdn5TFY}OaT6ML6QF3AynH_;`"
        "&`}$R_+UQ%Mte)UHj#KW8dwjeheW-fR^$wsQ-40`58`T5TeW*HEQzGHr#u!#cAn_h6oUUgvifME;Mv)?GqSo*@_)cV*JgDty=F=y"
        "L{My^d1<)Fb7Wra+S!#FoBS{I^~3jrjJ2W2`YKiQGp**G`T{-0u8bDweYt#W;E5k$FVf$!-vlc^`B;8k+9u3#`#;My*QA4M@?L{B"
        "V%C4Y0X)HUT#t>=Qg5%$a5&Up_)LZSlb@qXhEFdWtRW36X)0UL+lQZ^-tvG!zJ>epRJrvXpSSUV-0fRe>g#pbj!pY0?4-=PeZ4FQ"
        "krqQ<+i)43`ellyy)yU7<fdOB-;4=N_?I;nb8C%gz}uy=kB+1{ZDu`kBb4|G!bA5p?Nx+oR$(_k$=QXCoO*mikf5H}FFD4xLDatA"
        "8Mu~QC^3$?TT{#a;9k?{jtd=YilMIB(>Ptskw)y@q*?rf!rAZ+=@}7RJD53$h^dQAC%O_Y{r!QX7IW6PBC=$AN@tB~${D?ttXwqd"
        "&FTzT3R<&!0&u%&d!B5F#@N_`E5&gP8vdOTH-iKQ|DG6*9J!Ffe8*K=??Jbj{b*s6Vh+b(K+Dw5kQ#xn(Pqc(*ZxstT=RY7cv_09"
        "`tZD=GFxvyP<S{Lr}hg9bmNjaI49o+Gxdfe-f8Bfh=ua9^oUZy*fXdsGRhE^G>4$LQChTP)Ztqe#}a1o<1Jdnv8!%`d1fTPR3iS0"
        "DSO0GBkt49(ncYr*4a2{55E(yN2~kv6oCP}SWVs#dD^l$Y;vS%q5eB1B1_}V;h*;Qy#d?U_BQ3A#Vnn#zeY2DH;xL{uyK*WYE}nf"
        "w;apxV_H&>A!c_lNr<~JaN}9_VJ7F72qALt;p!duSiWpGYAsqE6kW7~zVT<;r#1pElzjP=&04q|wzFO%iHksEiInYMw<NniU*`@7"
        "{`beJSdB3N;}^UEz8Ig`B?b~^g6Lu(yLLEX|0Wdd)1EPV%~5cmzfDqOMzq=G(EqqnA1sU`)6)07#R78Jlj6G+_=2JNcB<CD(BsnP"
        "nW%f+m0rUPpD8U&lpHYO;iyo7rFw!1)AQYIUPwlz*;~@x&fgf;WUUv86ahBsk$4li3minXmRBB&2uXV?=5Ghu)gW!ew71@ph!7K*"
        "wUc%+Yf320=Ly~zLn&2)#`&z;fX^8Nkw9`?4wb|G2S4`LQ2aLd2A3Q_KOPQut#dCj<_aRjKP#&vL&tOSup9Ev`N<o1{My63Q$FC2"
        "V4E<5$~>HbYiYY2`UQN=s;D+9*)-lEHC5=i1Wf)1MicCw;}7icgBC1!31;49yWeisCBcag-#3CSZzFJnht^LhrXEA38d!TFn;p*H"
        "`SiqB&B{pkdceCd6f#w+NO7!<01mKAPv=<|{Hw2gy#txgbt_g&9G`Oz2nas;@*MPQo-*Dyj`JP;PU-Qxf<pmC0+BaGVAO6XXibqk"
        "(_H-{#{u!g1PH+#E!!b*N|*-l?f#%qDG(EMAhwY*TXFWWq=d2HB+uO9n%3CdP2cuOicN+9Vykb;*YrV{k;IcRvO3ZW>+eK2K`Fb^"
        "Iv@mIc3qK=3rn8gsM_XQ#=j#-eLeZrV|*8k8p4`}=UU0u#CjDF@v&CkRR@@YvW74QumQ`J@BJ(0%Pd3vM1;-m=Rg?0_UDB`IQwio"
        "$%iI?>J4YF(IQi6m$*l0;Y=a!6D{dZj4D}UqbKtxO%0DnSSTOeI(PQ?{`g&v)35&HB@)2LzjLvX3FCZy0^nRp-%}uYvZ2y6&KgLR"
        "?X+LWH)Bs#81AWW^u#pW7!j(xLg9rbQ0s;pW4OR>jm&14!DVzR8tWo8cOIsGWkZiEQDB{Qh%JxC|BhgV8P=Xg$tOZhJ~fe(!h;pA"
        "5dvbqr+bSsx2A_95YE~k5yC9K?Oaf4hCj0tL2SG$2$I0V?ee8xd$e%zz6j!~J%0A6YN?9gAO&Nk<h|VQg)4?D^p`LRt~c6UobhZv"
        "S|urJoWIoubCX=>tK~8h7T(5`zm}Bzd;_Oo5*L{Q4E@iv<|D+>D9dcbSSPxArV?_rn)@htP6g;hY~^E2+18qAx{|U;<{A3*nq3OJ"
        ">T2tJzW<;<xG#DOP2+i(snAx`r_YD8gBr;VL4PogTCV3F2VSO@KB<*I!LxH|FItW^Rc)=r0@=%6+WSEzmBEy6Qh-2*Nae#3(F%G|"
        "?!?k|oT0q59hf(_eX3-ujFj0Y9TS<~TH`bXJ_<i1uv-^C@Xp#plELt5TGv#7g4m2$O#&#XXUC#n`I2~So|6e)Fc(MR$8cT;aM(2k"
        "H;s#}$ic!Y`lP!KWyQc9%$W%nJwxI9<N^NrvON1Mr=_>v3L2_ZMZ}co^wuf;r#5Ib8DTR+-iF-}H)5N;w3Ckd-u3h@{LW({S+9|f"
        "c+&hKIgx*lTX+G3U1keb<rmZYFBFo+<k`2J)hq=f<qqIbx0m8A3Uqzj3`aCcANRG`MDoJ9Cw!Y4Bs?;U$ytNyYT~TMe#}s|)S7C4"
        "*}xOOFcn?OYlG8;eI7_Y<4lX(abdEp7N=W{$r*K{KZ!54w;Blvo8a(jmh#X$q1`VdOn&Y@UiuwtvAdPF$gcHM1LM}>uz?WFq1+D+"
        "fk!@mS14{q3?@&-8Q*QA*ueeceIANlNY#h05f$x%Z4#W3J9$sln9@fxRQ0pZLjlCrHvgL-eL&z3$EWvu@(?mcbLtQ8sdbU!h&)F&"
        "&eJeKZ;#Mcl#gkq9_ipRs4p>fW8q?vHTiFi6#u!q7wIlqn<tOM*jDi6@U$1rDjTrsVOYtlvV`o3FE_`xQORP+<UH)O@C$hXL3B{z"
        "pY}3cEFZbfPO#wNfko8uQjLQPMJ3t(RRa9^86j@_PYf9Bw;Sb#v2OL<Ax_q$JJU!sO0rI*f;PjA;Xz_{AM9)y0U3wV*BD-;`?N(i"
        "HzQJJHRhLu-2z=c-wLF^scN{HJfK>?*4@WjN-fg*y`;n}C0Wc+ZBX57adpP%KXsK<%?NE;jWJsQuJlZ-DfG|&O-Mc-=`7|H`nW3q"
        "0-e><CsiZhWNqzRuRgFlEH{2f=-KsJqB`yJ9{oRBXFsvqH9vzl)fCC!9J7g3o>u^V=S50eZ1_RhH)n)4weq_lJK#U92bd*y2=qe*"
        "GP&9-x?l#TWJfIn6s54JOOys({YDQ+kCZz2o(`?ANX#C6Q`{rX_1D)fuBE=@6FD-*?IH>c_9#c8eUtLhy&UqH=DP17>46aoP81-N"
        "ByY-!`2@rCSfSV*DtjW3+Kx?%<Fpcvdu72-Z3dj$J(g^)n~Ypgaf#2wk2AcQ7q3U9--ng<naq`%!&taI`M8nZ_TloQlEUnpp6UZk"
        "dzu!rbk@O`o2?7?zqmX(3XL=OzUZ2nBTrSh@i^gZI4OQ{rEMC*ur^#%vG*2QHr9n|T-(a`jYgScHl9)0&Q(%k&NA41uav9!JUU~R"
        "=DJPbi4r9793G7X$9<Xp>B-f+vSUyXne~b9z%)k<PgScTn(;>jt?>Dd9vD~Hg&zIOlT-$J<e=tfp)|USeXy0!Ez&S0eoC&T7R-)p"
        "zOxgB83UaNV*+nQb^=q%zLNQpkKlO@?#_0|=`@X#PO`525K33|5@e1nlvQlw5#Z$((o9b*sSBnNRh0pLclafiuiPhZUo6xaEJ9Bs"
        "GB#6q!77v4RCBa2h0mexRpDnlPu6JfWlW0<8;+sSyoVSkx%^ZpMqTKlg#f7h!V*W{`#f_?<d$C`pSCSF9q1f}mS<O32v~~ijOXbw"
        "?{Yqz(l{WxtG-5ux3J;!G4~z=EvxO<G#(F!F{3Is5;K?fr-B;9_+pbse3iAWF;%J-C+e|NIWC%n3|^ma7xOV3zezobv^pmyjB~)O"
        "m;<Tl#{5&b(Z}Uh^B31d=1@oUSnBF?6-Qy^mCsbi7el}BG-7_!TDftQ69#Jfa3Hc_aW^}A;ljctoi)xUeA`ud<x&lv6t>yGMqv2r"
        "=c4i+zMpja6z0w0sXCQSM6!#I-xL95DbPRp8+@}LByHeEW??9-$<MT#zCX_NOSExdY|n=#@(6bp1HW2?aOh_kI2vi0xk6~Y#YabQ"
        ")Tj-vjrX=mf#imV5mW6@!>T)a;y1C4lz5#dc=0`kQ3h14Py6Qvn>#IAr34;#{-;T9A_Z}q_5VJ>4!eD&HDa>I1ya(}tJzq%5X&dD"
        "=^Cnly>a@#{|9&)dI1"
    ),
    (
        "c-mBb*_NVO)9w9vDSD(;S^?3mfQTe%p`t~)+4(*D53CijIAhdJ4zo;HO*AuR%rH4Y5l@xpbnfH-ncPX{Pf@cPR>Smz<Z<m;Jm%96"
        "f}--R&Go@+`au+q$yIEf`PX<U->70KKjvQ(g|0k)ER%j)rAjwLC;#WUF}UxoLO*F$(eZ!ixAj-9`{~)Q4PiO{Aj;z>J1G=B@^?<{"
        "J?pG1{+b-S<d5<v&5)`;9{ka>klM}sgOIg`(4Ifz54p%6`#LM#j(&A=6Ls03|EKVeeUQK!{BT1&zXGqg)oXklcmAW?-93Fr>lJ*p"
        "c5=V2^S5z#$5w31hfma;eD$~>d><4KIj64>nWrco;0gMom(%(G$j9Cj8d;}{7&lp>7WAwAgjfC+@N7@+<C8BqZ_-rsrQ7^$%E`1v"
        "#UraDJvTdU@XvIAj%%Uu;`#rGTyznx@}4~CvA3kbOz18=YA)Gz^cCD2AKN{9YCEnMtD`rtjjsDc&d&5}-`rrQ@C25We*1LcqmNXI"
        "^Z${Ytn!avc1Hf_qczM<%i*iruSOi;wR=8RW4gh`ZQK&_)!bj#*lzTkEEP8%q(|_cpWwnrR$w|R9zOn-_~Z+Y*R2vN^cC`r_-um{"
        "eS*kRSI!$YxK>Q{2cMezxMY9$dlkr)*5S+XiT1+t#-|1>NOX4^IfuWa@&`EnxnQ3YaXzrZcoKi)(4bf5*xZ!d>ER0!&GuUOp{hPf"
        "3&+Jfw`Mbcft(+=++fA?YoD^JJtoN;4xgNNS`CMymadnU{GU^yzdNxckCWBv>5*ixh~;?RF7)qIrQ_*8a6;~@n-$@u6+*9u)%oEr"
        "UPZs!G~6zX>96^o=p-rqq*_aj5#W}n=Deb_-BIO6qg&!^N>x*Pur8<VM(yy2akC110?GfkqKCr#<`W}^r&hNo@v&TZg}!NZkP;E!"
        "C-(|5hgbMkGN+@rWM!$6M=jE2W$|~Xgk7+TFe%6%y^jXvPVLUPZZ~OfP>Yo5p4^5v_MitnWJk>H26Dt6?tOf@nqKtQE1rMo`(*u2"
        "N!;l+iu@^w{9CJ#uNL!_c&fdCzIGLugABJZQ)S=2($`+8ym`~<ZS+0aSLiMn8(Vr?aC(paz1QdyaJ?n8uMaUo<CX|TNspM`hR&d&"
        "O+3YY+`}Ro!gV%6^GPfpg9S_Fhjt|6HdaAoeB**B?z08QV*0&F7vw3Vr_a0#<ICko&l%v#9Fy8f4jDW_5e;^M#!h<6C45`wq{{Tv"
        ";&{=k+`Xy^G2W+2c~z?qxpP?+2yg1Zl&rdp=JpQf;K|#e$<EG)+Qf0;4Zra;u%oJC{*A!kuT{yh=vw#p<44-U|MARD$?3~&cKml>"
        "!y1U2{$GbaTh#lO+Oo|mWNP1@$8+`xT-Z6~*~%aKiPVgyCMKV7{fm2BPv)v?xx;H#W?~MD_~CmWTu!y+&(1eF2j^fbw}B4#ROQ1D"
        "8X@ggs1-Vi&==2eG1PMvIA|$^M8%Nc&TqFzdU~r)=-la8ati+_LaDZX$lnp-|Hi9{j&ck=z*>$+S!#bOaL7vWi0<@enGHAWQx+fe"
        "13k*;C^ZxL%x<vk^|+^!ZTsx-`Ch%S*Rz`<ep@p3E(S8Z@`rB8a}{%q5-(QNY}hsP^cVSpwks8VHpKHEeVlR;Z^@Tn8`N-(k0Tc("
        "u9A6AI`F;T;}dYZeS}s_C<D0YMLAx;8a`P|Yr}<Svt(aqr<c2t(>s20yz8Y3?xP5W#OvVKUVLbFaQr=ooa@<esrkdN;lLVYE|+*0"
        "gvP4L{TW@gaQ<oG<%&49D|ULN`OeMnqaUh(xSa7i8-8az@lEB_q}y0lp5KQWnhpLFJ?NW0vg-2>2ajV3!K;Ba@c1(gWX5kZluowM"
        "ipl=2rfVQ2!ddCyL8CZLDt0IW`qZUdSyJ!cA$A#~8U>w%WrnL4t`494qk-);l*0IeXUp?SO~A{H@s9CB?)I_C?u{XWYx@=k@}MI3"
        "YP%qkX_R*N4@yb`!0GVCZWlbjNrbXK-|gww0{e0#hkOobdF87{izIa62Z9nq7<@46-9gxS5nRnijJyF%r*gmUH{{u}D3lTtKPmY("
        "ePdiD^sfV)gSBAK_jHa!<m+R9q@PHkkSYVb>4k4d;5<7CDK=90KgBDt3RvqeZZLoFxa^_?PnEo{h;f)sRU*7nv`D90Lan7T{#ucw"
        "E?mul8<Gb0XT0d)7serc=hJ9|i!AB>{Q<w=+^=(xHM!mFE%d<^<2S<<@oHM0Kil~E@VR#q>QejW-ztbyYvF9gaM6E+-XVWfmLp5J"
        "%NZV6^(cN=B&4_<q%Vots5v~F+kPKt$aZW}_eDd)IhU!vdpK{oSHZXC8~NE{War+b#JZ#7=hIz^dn!G?-!vYr)Z#7I7@-K}e?FWl"
        "`P8pt7W0{N#5G#-(yWbMFJXTUf*st!CdzpxQ>XWL%*{^M60F!5Mg%E3<WrRl@Y=Q)xj$%XIQtLydOtA}VN0*`Mms$!+&Lw?g&9PU"
        "qjxrl6_YL-!|6zXPP|zee<1b`q}@Lo`a>TJ$u5Rh&|j_gSOmd;Xf!x(BVW>Rf4t~vk;*@CH4~wFeZh5p@KJK1sbXfyccaB`%Tt5o"
        "W}*;<r-r)SG2XG%4ZV%yQdx>Ce=wvL3^iga>Zn(^7<H*bOmTN_V&sr75Zb=+Q|*drl0+h6P8rw0Dn1%!$UA=Uh^>;=n~T_zC~XcW"
        "xz8&A7dobjKBoUK-VpEf@QpXiR3R{{vY?qGyD68s{z^BkW6=|Jq0=E>bH9nZh{ZGv>U%!f(w7?@vfP<9m|H`-{*R>CN-pmCR8;Y+"
        "6?Zlp^EUQ+BF-5YUu=&SH$*+A6@f31L$1h?Di*=~)si7bXD3`A(T4o>H*YXc=gWqMUo?)V8~jj0KHn3MarQQ;lg?T7_;<uMyZ7D+"
        "j#wysZCe&#BzA|(yE^=>AXsoO$2h@ELaCfL*qyaf(fDAx=%TXDz^sp!N`5epUVC?TT)f$e5!WUc(f})JalbK|TT4g}<N}`MB2=n4"
        "THMnZL-$9n&pvBLWFE)C$2_<@88oXNpDpmB*k#7yK-2$mgX80SOX3|N7jJwjT<{6FAsrAU5YHMlX{YAK9h97f;o-d7(=I4B@9iqM"
        "fK5g&AbFhQPTJAzW2GI3KN=j^QjTd{HHA_ki4TamrJ3vW)vI&f%LnGsPhVh_qw&8xJ?v>LJU#SGcP%9EGl3(P;#e%{5)0=8-?o-@"
        "5}=cyB>GA)@|KzzcM)a&8huHjZqV!8K2E7STMA{(M>gNc0mdPgX+(70x~RjuFuFG3yw|~aN8c5(z0(s|{!1%ibu7y_?%?M<{$b<{"
        "uk!tYg;L_y#lt6cET@&7WWJ4~LE+Ma&;-n0JKvUq=epF_1?<8_<=p{RG(Tq%;yd+<z!_8e(r%UD(gO^XYmJse9MbUpPYB>h=rpkp"
        "3u2}{Jv-CFbM|k+;J~XxPhvK%M(-rVJc&^=M$sSortMm?HE$UJ#xy%T{R#)K!%w)up)Qo~yDU-ZS05j?nXWF(iR&WGHIH>{HU@z="
        "RjwJAN@bqOYsC)opYap<XW<Tm4@>3EojL!S%7qW7SDhua2d4A!I45EUQ9zm1@(ZD()!}f&@JqS+3A{pZ?wlq11=(R%jpp_%0%UId"
        "r{I;jaJTt=Fhln7%DBx=hxgg@FXCmUZ4|#N*hc04=6mf-eodS(ls}l<g?tb;_ypW5`G)A}B?T4*m4r0d`YKD*1Y_SaWbTVbw_^_I"
        "oh#Xc<MMC@F~$86>j<Cix*Eu{DJs{iQey?+kOPNgu5%1~=0iY_k9|wCocTdjFK|l?r4;w_#@je%?{uwCmXSA}zVK#$bO5unrzv^}"
        "Su4dlXZdLji<s#b(N<jspWQSHusWM5?Zca8uMSB8PyJX|aObAT;m&`+Z@;)<PB>^teF+xfq<?E*b-dLO%3!Pf_~lTSbDwf&>4`VE"
        "s7)|6#X(BE7+|0<C-CO{pjCbqF?7GWsqh4(<Xb4|UEsw{?F_~TAkkhr7>KF9=;52=>kohMd<efh@%XyoA?J;Q4@)Iy4`QAsFSC~h"
        ";tu)qsS5pu2B*?xm2y4WoybxGzh+o~z4tLbIEQfo@j+cAwoe0$qU5^(3KW&{?iGgf@%{i;Q;$y%FDKWT_ietr|1d!R5V8`9XeNLj"
        "cjJRvBAk%8=(Z<FIQ(-KyAVB{&z@C*uWwF?LY=s`vPR?G;1`(PpBCMrR9aiulCzWACWUm42G?&fjWx25=VJ0Lx)`DOAHjy4cD$!T"
        "Z1(IGboT?^>?ysK2e?q@pVnycW{Ivy!d9s?J-#JD$?P$NQfZjss<jTb@tViNfjRMano%3y+HNX6;bs}7D;nsGPW8@&ta>Wayuqxi"
        "()U5Y;78qrC17^)DR~x)D9vLTWq79H*MzN~dV+_HpPW?T8T8Bpwl+mhxv0w%^^KpL6SCHGt!?vP2nkfX77l?6L5ab4pW7lZGfIk~"
        "XkYxza3LY|%gt<eh*5Q4GMJ6_Io=X?0nQs03p9OwejL7t+nwUO9*KzgjV&ie3O86heF#!NF0UDLodTD(RkLPGgDjzvi++9|0xAh%"
        "P%KgEGa5*_i)sFoZ^oCqQxC{*e!1V-XU%x;mLCF$ktW1Uq!CJ+rhFW;EL2&2_3V8*4Z_wo&q^`J)JloA^nJMQErbM}oMN%S|B*w4"
        "QCGh-b{Q{55d+FLZdN$nl7azviB6Hmi<FGF1Rcv+tRa_qZp4%Q_Xr+cl}vK3=P;Zvy>5vT^k7|-&N{RVDX|U_E0u*xgN{<xSdy>u"
        "iIFh7b0toKyxd+@sN41NL1%zyJg|`Mw%*w!6~bw^6K*hm7^11%h(QsL;~F%o$WTLXMz%?uC{{rVk7F3UfN_-?6s(N5=YD<I?aA@4"
        "&v2bnB~^aV1Bz{e`OlfwW#+Ke_Du1K2)e9`G+@e)<I>#_;(f`coHD4gGe5X)+;8Z@w;9J@8yvD*`~3`#5XZv3<uiOTJ`SYiPstYY"
        "0HGG!PiR4Gt}a(+44k!Hw57;GR=@azVbYLoObzQ9Tc2OfSRHl}+K{6A#+YJ4Flez(N%zv50);c0*LNLe5>oUpja2hh%)h-C3nR{u"
        "Dvno1u!D}-(MlVz+LtAvj_y4T)hlMm6wsehk67+jSb#MQ|FD7wmG8+;TO_zfM>ERye*DNPz>a11nXehOqpjZndYr6=2tw*Md-cX0"
        "qV==hNq`Aer9;+wj_eHX^Q(a4cf2kDC%zdExk`csWz$>Sw*h6Zsbp%mi}?D5nfRLf{%IH%?VGSV;}ejI+Pv0snyzI8^v@(MpS;<9"
        "{G(XBuPpEGB<xT$Rtiq<AbfdPwEajmp#sbWF=xN4;3(^-I`8mt_$2CB;@NwMoNm>XjI|H(Oo~DCC;GefJ6!8L2~AjQj}MX;1|_nS"
        "KJW)Ih^TkYuAbW~kgP_w*;rqgR*dP`H<XPJQm5gGPb6cDUgmpDV<9Uj5@+z}gPyCJ>%AX_5hsAHPuvKXCQ#!UjZK<W&&7KuO*D*Q"
        "v*hmvA^5Wk$%C^ABw9NpuHft-fTyZaen4D#Um5L!vtW^{DSfRBB~xi3KD%yJN&G>KSoXhwPvO^6f9@EPMS^YOK6G-(=O^$i64cK="
        "%i10_EJE+bfJvr#y>H8&h#`)pn7EBqDAmE9#EIf&Cv_J{aD~wjUn-1y<$GFVf?Gyw2OR&7`)4=Z5>8#zHA(D}C0h+Vt?GnEiJt@="
        ")ZTMJ^gEmSxiU(Hh~BK}6}Y#Uv)ZmQr%8kXAw~|K#I@qe7A+~b-kAEDEV4VZ$j&lD4eA)~g(o5P9L%YLIU~-~E%|E7NQBbg>We=c"
        "Uo6lpk{Z6Pa}tx1d9uP5I{C%`h+{OsHB-4R`~i2!-~06)b2GQ!f?vo~X}^vrY~On8R;0HiU+v`5%P{tr{TvL6b>maRgk$;Q8~K}E"
        "O-Jdlq_DcJC0s;N_wKNWDj%h9^yq$RL20%MHp7-jxJmSXSQhGh$Kd!o!|V)=Wh`#YifGqlC!le7wo#4Qhh%Llw21;q;U>qQ7OyJS"
        "V0o(t$=ZPQ5Iq)o<E2J;^Xz+9R!FRZniW&u<^$_L&xqvcQ|uoYZ6L!M)LHK{!i@7{xisZz!!c})vA)d@s~fOQqFYOD@N{4kMOWDu"
        "h*8~R5kQr^Cv5$AF#?*b3imDFX>XR#rCx}(iXS!uFa{oD<c)Q}z0}hpfRH6W+;3oFYUKu7pwe^`B}4}}J?4fmrDgEe$m*W~vd};d"
        ")r{iTQYuFYq?coS{g5xX+xa8HP}kiIX-Th47Ow^XOGn4@>>b2}QlIc$rW9clI_VbTov3<O;EZxXrM_hLno$wGF}~h$!wlQcJ7=Gg"
        ")JJ@Db(;g3adn<Yxl7j?tF=*gIDT6Z7L5!UrJhQ?`U5NaREi6ukw{IN;+vj!i4I3u{40^eCn{2E<t?%C6X{_qHP(*C*ZtXP<Psq3"
        "91GXu4}%;<$WRgUmYjpR*dUrJ+K@4|iYOY9X|d9&KX7F>pL82B@VD1fR;#`vyg9)@#sj{(ss`Z;YAjQP0%%0%Z6(72&d*dCsu8!8"
        "_F+bki<7v6OzZWTKVDj)gFwc=Ut?NYn&3d)>lnGOqea2dNsKw5?P5?rrWJTbv&TcZG1Nl~5Esi06O*paE$(T8zb2(a0i>aTZ(~SB"
        "1XZ|)J@WZBjd=qw!5(9zZ*=b(slCr<XD5~DOU8idO(;9`qKh$v;kJ7SG7QXChqVILa_@ZJuOP)vv!4Jf-<FUB2_(haG1GqnU8Ono"
        "+5?l6u)r#I<w@0rB@f(Tt)p)&1Et17NLB|qz*<0XoL?a*b%dy95{C;cD*4nUm_(lb9vysbRjzfiyrol=T1o=I8Q&>eKVi4Nb}(f7"
        "7E)?DC;9*%1?<}-k`PWNtxdAt`!ICnGE*pMj_z44)&b?3Le|oR$e3!1n-xZ4$BG(4*)MFOo4~JKHH41xsyrp)l@&(o-~vJ8ng)$?"
        "=wVBPbp`99-6A{((OOaB0wRY*+8G%H!JRW`4Wm$`dc$xez{w|r!k5OAS^omKQg^o=Ed^F9<Z}eJDwq6dm@^harIAwGhnmEL8`l5f"
        "x8<&w<GM+2!XKULfEIVqYlZ~-mm4HDp`WVgHBVoW2<NTOvyx$uRvvj7R-{$ed!Rkwqc@ONd(YG7qAktD6BD?TW4x2FI^a{zgaOI}"
        "nY;hz2r;?m_mrVB{ZTnKvSqN)u|FDw53rUV-;wlEko73#hJ6CJ-fe&WIWmG{x?|Mt(I&nDI<mO`EEiE~lVT_nVKY&#Dh2(7$UH}S"
        "k6gn%5s_<Hp7jXmYkhqjVvJo3txF?J^8JSL(k9vxT$wptRvz>mOjLD#yE|gc=T$W3n~()*t!C`0JNl+Ga6^`txc9QAX}NMTucyv{"
        "Qdwn7*9c=v@zmQ3>hO(v=iJ+<vhUnk9dM_F?7;Rb>VtDBaW6pK$~WHWfy}rWLH{BT>TPVU30@0m&wVerI4UEuoNBmcSrm%Zox&MK"
        "U-P%!5lae+xlVztwUxsQOGy>c>LB5;1i$VX*kc0Nldo1kJ)<bQe>ciwL8Z~5&|B53n{c7gt!Zc1K*5(gJ@g#zPabpz295gPR>Lw;"
        "Ii_%sM7p+YezR(lV0(7}{hsD~y}?kIThog4yw<CHnXxG8BKuIo<qruk7sultKOrknb4RU~1tf%y)XRpPH$q77e^SOLUtO-io*56t"
        "p8`MeA`b{AM?dbJ58mJ)GOie3%bTwc?l!mIDQJkZP<X-*--7Mrj2Do)DGQuaBSjWf^$XOkQ&j6V30Gz?n{s4mAoCF}cpFd2>WSI="
        ">0^=mqa2%ZyAl!AUGv=!LPv>^gm*khYP3Q8K>u!IRvGfZA<w_I(U8D!whKzTC|xs^%_L$7hV<$fd93wX#5$$&yI;`GwHJd;{0r7g"
        "&RQz$5Dpx7p@tA=Jm&$4T}A_`3RaN8>V(|C0mW|JLe9>!*`PsvAH4xtu=zUf5UR}TON&9Ho`w~}o&qeM`1jm}vdSqM#57<uQzcUd"
        "<hvXXM#+i|nrdRLV11<hCF4`Kcbc_{!l^BfLr~+{k;sDrIKt|U$*J~oRyRwf{}_h<xW4g(h|vyN{kh-Sj|B)L!lmui(j_^DARoI#"
        ">S9QsM$6avXf0K){Qkj$vOmzAX$*C<V{^b-wda|J%;GoS^w5Ew!W2zSV(YW%q_j)`$ta*7P`fkU?dWAOBIVVh(Gxek_|WjMw?gW^"
        "JGiI%tqLg7)mx?K+I`?5mp3KAfxUOmAhpWItolGI#q*&U1B^Se1NjbUz^Cd<xG!kH(qYcCW~RlPC$Y;+|6Hq^2vV!|CHmUWGV;Cy"
        "PLc3m6f_sI%y0>WNGdjEu?7lK>VIdJ3+8sq?>&s{EK#8$!GwN^vF9=dxGQ#yPSk8;1};k9$iqJioeVUeHpu<>ib-Tal1O4YbD)sV"
        "M>zu%J>_Puf;PnRy?-{WG8BpiOCBEQ4*IjEa+HI`Zc$WwNPYF3VvrLWF?x*nhoP<ZzGNJxM}jR(YgKl!rk9kN=0U<S2!|OLBfzHs"
        "Or?pQJH8KaJyvl+c^d*Rwnp(WAhA(O*;`jge&L7sz*fgIJ4X86&%h0-ij4V>#CSrDQ?nFd!8%fTFZls*Bq?qrsv%4=SO368zXmNN"
        "o>^OFDKQSyiC4yW^ob1v!Y-t1@H~c2qj?xtiT<;Oa6eTd^@kN3PIGOS20w3iQ9tb{%~X+nn|tpIX7IW5z_8o)^vfvZt=a;2#q54G"
        "VD_}$sh4(W$*orGvD3+E7A4@U-kO+ra-<K8*d4z47bsOxA6UB<gKggZFkXOa${}7_>9JzXj=Z@}kf*vZ>ydR4WCQ8?qU>471(nkE"
        "H{yIxLL(t>8aH#IHV1(E>1?pdP)PZ`BwAPY1&ga95o%!l)h1Vy76EF{glcTF88p~!<C?eBM328V?vLg%1fyGh7PWWAEmF6#SYjom"
        "Xi|ht46%-&TV>;&uOvL449a6Oko;$Q0##0R1lIiAxl|aXS=~%*n-6UD=x8}gc(kfzQU=j@#I|A<Tmkt>g(3K11%E~K@T=ow4Yh(w"
        "eBNDJIzLt~>1|<e-&B1m7QF}&^c8%mdF!6RZ%^?x(zKOR(>GWiP+avFIw(qtTh8tfsJ0XzP5x}Kbe=~5I~p71-dhP?4A1fi);VUB"
        "dNr695?M|Ugj!Z|c85x2S&fP34q7MGCXaw|b86$_pk`>i`QX_y7>IIY=5k@sko1N0425F1;3IAGMKM+RAlE|-WW;+tb5IZ<I(=27"
        "^fzZ<r>|IFkRl^wDpk)4J7Bvh-f@xSDfJe%4JNB0t?(QeCdG)SYOGXS7*Z#azNJt79K)}jz6fz%F<S#J{mZ(ICHLzA*+*az_?aM@"
        "MUC)Gn`e*J7cj}}%|0<P6?xI#%ekGxN%ki=y>)i|gFvBWm=5D7(t17V|B*@?2`1s$)jWW;&W0a|43Y5_Fg21blq#}o{q9OboSE$?"
        "T}nh(#?0s&zWSheIu^*g>=95JaNep;V>m2|UfthV$#*-(A01;c3Q<jaDr?3b%Me1O(i-x~zKE^Kn9RaI3F7{1ZZJR0#;<6fxH5+O"
        "ybZ^av?Ddxtpe@6lQUWi`}ty!__~brH}brNo*atlmTaXP@}i@nPG&aHoW|~??rQ+nYvK$>$)F?TZDhL5ebOJS{>y=Zl=$(J<OKu<"
        "J8Sk=OtHBkXfS$GLiG;DA<(?PEo-OP(+)mW2yfgQdSCLDb$(Dv;(V0%VFjKkbcPk<dT<Rzbtm8^OSTfWuC(9V6$6MO4~x*M@{m5j"
        "AKghGN+O&(AGzN>1i_;fa{$pCb7zUP?+}DZjA-i$sSLS4$QalY#trccV?Z0jNvux|%_K&fxaCv#4A`LI6MhJxo}79g*(Uew&bkXv"
        "acZ0vh~^IPYvFu~=Vp6SN9SwDV8=fN(p{#HR@7q+YvN;mobl`&?b@q$w0lkT55-$XFkvf%;T7>6QSnOnYKz<dr{n7I-%gK&49Qw&"
        "tXscu8B!vX-hbLp`-q<mX2@j5U{xZ2U=Vz2hNw$$#7_0o)h<4Ix#&L?$!kkR8Uzku2hM5V=znOr<JyinhV-+D6N%TH9_Pg$JRNfM"
        "sk%HY7+$IeciZq<|Bks#nNh@fT%G3l8<+Ui$KMbuU54FyG%5Cu%BiP?H<kC5m%lF1ft{jT#P~a@{Q*Nf?vHo{z}PF^)PYSF_LRin"
        "nNFV5Ve_URT9t+w%MbSkO!c|xPrZXJGAAdXDCnHV-me366UAJL@mrKtpP4Z|Z<ggh$TrSm2tw~*hq5IHv=>1-SE|sy7bUDK5a>wd"
        ";e}>!Oore(OUddZY_WJEmFtYL!rstsIi5Gg^jP{Y6y?ITo#O{&l$O`>Z<aGfI>TLPS#l=x{D<y+^k(%KPQuo=PUin1VXJ+LY(CZW"
        "<)H`|;SAIvW=i7K$XH1I3)GW)RMoZ2BJVs~1X-frHArjbZ<dQZNN4a+RpZ9*(+Wae_wNeI5aVu}wS`&em#8Qhp`7!`F`yt;%URx`"
        "ujk623XJz&?z9hE(OX(TfDvdZi2`P$`YM=sKtd%P=CJ7Mbt1M~2E~A+F5i<|2a6{bja_KHBy|@ImCh-#E@QNmU_YfVXEy<aX*8X*"
        "5I<W>w@Z;EVDqtwwB|3#wjt&#if15VCQ+Va3ytb|HCQy1y0;CN#$POjbDt07_e#OOMnLjJdT>dabnYVnrpI7TQa<eEJ|-;Hsy}|K"
        "&;=Z+^4SD9W6We)Cqx?ktq&Q$SJaY-0eB|Ke`eyLV$Sw$274~F<&^H6S=Lw_ezx(#_L?!)knK|)pK;;Gz!&X7uC7#sM9q-&%1;5t"
        "-6$&!5`jK?r07eeP_X|IFcMNF?+Z?^#dSaM1VtmoUlHrdTsXb0beQkY48olA%*_$FDI+TGFb4Ibqf9h*HQN{3(b7rRKGwG{E>$p@"
        "ats<|O(BkD<ZXf_`imH?u%p)=?SaisVt|S{)`#!i4)sIMhLK?zLOgqjp&a<s`(X@~(8f-Uu1L%algsEGh(}kAlNvdS<Yc{kgL`U;"
        "j^|-bkNZ$|?dT5SHqK?Do2rY*U|n;!wYy+ML8_Rol-%5YW6zM+Ivs{9|7^rJlsmF}ygM!lGt`n_w3`?yXGShRPy*d($^B=fK3KdH"
        "+dmi*$VJ{mCI3LHa3n)MoBD@Q{6lxZpq{7fz{v!JvSTymJWm)9^B0^?{ptrTANL|xW=5RLOog0DFZtTSevFH(V0%?{;SPp^IPBTA"
        "Su(U4C^|V8A6qYDW$<s+#%m_mh)zb$W-t-O0W^XFxd&3h;?L?Bak(o{JsFeY1V}^qaSZAyiIC5<o%FqSF)4Pt5ZkM^(zl#2Jt2Zp"
        "&nNLfd&{vyOhtpwm*Qo~yTx+*PFCC;g1Pbj_)I8B-Q>U6it}h_h%*LR)@Gomcf8xS-)L6|77SU@v03Y9Tq*!9texD^g5?<Mo}Es="
        "V<@F)YucOilq}gXpegyfmj<MaPGU*0)>FQn+BMpErSPGB#~ttKYJg)Y->KBfWClII0Vs@6)u|bL_zx{5=Xxr$TB0Vv&Y5Li0YaM}"
        "#e2VY7JM;6Qk#o{66HC}zm_%ID`XN=;QWJKWyO0gkx<a@;F+u;_hZ@&BM!_5(tyY1eIiaSF=F*x#=AmlRR*bXM{lN;R)w9mqV6G`"
        "DB$-yERc7(D*>Juz2s0WSvS#}mdfTFFa&joY^tA<TAO6>Q7R>B3d<Y&w30%kFRY!*Xy>wwC9EGIoS6xuFUjYC_Oq1fNf2oa(-6&*"
        ";wIr9@ZPtyho0|=u_myRPpl_i0FUEz1o)&DsY|hVVm=ZN;j<n0j|Zfbw)9L0kIN|JqvnOagzJVLjf3J}3MOCBXp0c^4wSb!WAU;5"
        "?Xme)&#((_*1tatAGOymGNy%{*JACRZ$D@$RPLQHMHa5V#Vlxy(4*@%rQcAZUMOBzXAtQ(BPgi;z%7~eUC1ja(wL4lfx|jAh{_uQ"
        "ST~;}S?1d{R{sTc5yPq^DW>e_wi}iWg(_lc++Y!=pDd-JTv>~@PCscdt&sKr@#e=b?$>i!C9)^z{+PXQZ^A&kRi@?{Zofs-X$Xz?"
        "!#uhpzQGV1LO+)w09W1%43YV@Tm~+NOhK#urxkl<0{U2|PU0AH!wV|xqrnepRdGB>Prfq|cX{#Y>{y7-kJiL@){WPbZaiXyOfW(d"
        "_T>9-R(&a+HIxfK+<!5JM71$6Yqgj)QEC6I*bz(Z1i@^f)b7~7P*!rvNZ$uTLi)gIh-#=A1zf|vAQVc1t<%it(t{a{<+IqcvVMF2"
        "g=DBc^|RZZi*@#;(mr6g#Jb-iY4swTiOtvyM-h^tRn1-3|FS$Qv}@!9%i1?~2IWqgbRZ9Aln)&Vj%PiQws0uKXA}Yu)hfzCy<i8$"
        "=^C30wHTyOv<B}oM#rK-a{NC^HWO+mV0vn}X&&&}jS*1-_xRLS)@fHJOL(xMTe3Pxq4-S>McZB7-7Z8Fhx<US+N~_9(-A+gq|(EP"
        ">#Tut#psaFl7B$}?<G4f?HCoJv`o|wnssilQI=2*eK7c^DlUKtGv4ic(7LP}Vl)nC3@1;Y6q+X5S|{8hq75VltebVmVcYE~%Jo`$"
        "qLhc|0JUM_vi)c*S{Dv>#zf~74Mdsxc=HZUi^9RJMUph1{!y^Ta@rB;%qavdPaz^^;~~E}DD`!f5=vtnL*2LRi9I%>7QGr{gd$z{"
        "8dlhyj?qZsprB~DB6X_VMpwKgvZw)lp!L%faQ}&Cw}-mssjc5BZCsS6nA{idaB0mGuwJFh#?}&z)tSba;(Jj@^goapsS>%GQ?T7z"
        "<paC^B52K<PnG!hNIDKkJnCzAXo%`Y4`{Gd(TNz=$=j$kQF+eGEf@H;O`XJLR&DT@;AaQ2564F+Mdk;=k(_io%?(ki5W6wlpV5xe"
        "aB`L%B1soz*IIjIpIuisQo<7WF`PVoG%P+2(r13^S<=PW{4Xh)RW6~g+Sx=+uk_f>T0Ch9m=utx6Q4?QT=N1Wlp9&^G1&*cKyjh@"
        "6Mxy#h+*qpPt^)fyc}8?983Q=1Tj+xG!88yr(?7M^no^^Er8_yoF0^0G{eunG%yg;_MrF}S=?dk(^ii$#KG!iE_gzFs}@bKnt>ph"
        "^qQZIsDxxcYRpu`N)H=h0?YqGGg!K*!Y~K<6tP%LX#=drdVx7Jh)7H0_-q|xKoI2@5Fk-X#sPF_m-eI;#{C%3&UY-GgTXj+D<ULF"
        "fI_i#QJUm@3PE^cf+oOYOpYaJD2H|i2ErRQ_IP8utRvFMTWg)61SD3T@Am4G(jxR(9z)O-6`q*c&q)Z7L3Pfaz_y>{LS4B*A`AD{"
        "^M&r$F2b1Ns|^_GK~4=IJ@iSDFgmy@+AdoEz<B{;c7AvPQMQ`DdcuTQ5kQLG2m{^31REe)uXy|ikWO-UdKuLiEhV6OcC*-J8T>5p"
        "H}_`|Y|9>e!Iwf~iYbuM@=EwDcqp`3H<jq~FnVCNE1Va_AZedw*u7>uN)NRu+f59_ylcLWFGzG<AH`(x+R}4zMiCdAH`rV>&zK=5"
        "?7|fq@aEnmig8VXg<hd~NO371x(6-JD!*R~0GpI$M7TxsMOQZ(7(1!asICXJy8!y7@A$7d`<TzQ8ia7JolS4_uv8P5AbF!Gtx?`Z"
        "mIvoL+bp9rRE6mPh5-_dQcH)}|I`^-=U>?(M#&ep??}y>aeic%w!@CM(U3X^>C;p7g~>6fk_*AyW@_;I4-V}8l!)xv&bd~z-sMWe"
        "P7Nim-q_|XU-ShpfV<IV24w;Yk&tnpTWF~hKeu(!Yj<V>qGtqFEXw)|G;d}hKUlYg87zC;EPlIZG;Nyc5l~4>QyshYi;kpyv)AO)"
        "s7E^M`LRc()rK4XQ&?dqA~hrMwEZI3W?_UOoztEPp+#Q<-nok+G6i9(3Oz>-JBcFovo2flFqbk{24geuSBjWX8O)BB<VJ`5!-NFC"
        "xSL_J?0uiOOwf3+O<4G?WXm2qmZpsWUM+?$c0*WvlCZvN$v7Y&X$aNMVg^42YWL`~vJYu~CcUKTrC>O@WU&)3Ce)w^*Q(hJdVu|!"
        "o=5ef$F#yOcFak%haRghPQN1Rl4G=CtZbq4;{}jwU}w<OCHKXMAE}sPxT5&lorPZ|g3Ohr_>US=E07OGwb>K}iFg7)(6oHfx?)Lb"
        "TB5>?VS4g{xVw3S#@fUrBLUNCw<^T~^z0_FzWbe(Z+PPnG3!sVf-x+b_J?Y3&gA82(9bL+I8fU8bZJL#W<zk==dH&WtU{cGP%}#T"
        "A^w4E*W;rb)OMo=6#~ywx!pupy;4;LR2%NqnftbNCa8Z{U05VE3{V&q6hFB^&eVrR0toHduc?&b_;QnMaRQR$nXhKy4AafMzWL@~"
        "y99f16Z)90TXs)?`!%(BryJ~~$%Q~@FG#ZS%rul)dD<}t)F+o-8dF6p`Xptn<k|!+s;YB#-h-_{CSiPC=e3ps&{3WUy`74|{if_@"
        "as4O7CIjw2MozkjijMXAGu1t&J!<ix0-LDkwTRN^YF4W<cr$}<k$k!G`0jnfJh<#Bz&d3);-d1M6gH?(@clW1((Fv6e25S1T^3#c"
        "zMvPn-h$4mVyv9!itxmm#4f@v(~Y5b3RB=7EvybFJ~12Z3(FmR@4|yNdodSnRLGzwo-&obWAwpx(VL4TzrB7~=ZU92n0nML#n!x1"
        "Bi5gCCm&(6&>XQ5Bs07s$e1sw<A^m?o;1XjgY(0Au);wvCe-apC4ZgsMrzg@2TJFgo$#KiG!t*5{t~|bt#A#*NXNW!yp0zivY2D;"
        "0ou<*^B4bUpd`@t^tDQ)QiYhj`v@<Qkvs(}Se#y6?~rTAr8{K7hyFnYMZKdfq=YFutKMHS*0pp61=N{M$G4w1-i0iWD2Qo9H=Zcn"
        "&1?M@746PSF{N6v0#Y2J<4?4PP`impLG(pc4%*n-ZgdPi<YV^>{89JA@4TLUo4rL5y(cY^U~IX=b>q`r0s&yd9Y8~JItR^ngjEqK"
        "g%Z}}z$%TY+A0}S6<q!2uaAtfV?haPR)<Kwa54jk=n*z*W-L_veavOXoc3WcIW4KPhGjeK9dhUV^wA%T=WWD{ej_SK-HMvyVU4+r"
        "5jKH|bRzDvN7+>~qLf5MSoMRLQqei0OC6vjtml<*F>>K8HZo=(YuUAZD8v`1$ot?nsvGYYA-D61@~fuSaJ~-~5_T09;x|VASfN!m"
        "Z@R;pXLv7dF(o~I{Ei8~-aMU|08+W5ih63$AQ;CW(MclUx{a^}koS$}f;adI0iNj`3RzFv*tkG99^WT8L%To4{l8e7gU57NtgLg8"
        "dwe!rzh}mwMrj{GmCZHNo)HF6Vn6wwL=~QAS8(ia(5U2&fl(kbO~1xqDiqvzT*3Yrm)6DE9ZhDVFrsUyt%KeAwp<yD7%9_emFIDO"
        "i<JY&LXw=4&|lWG8jxi-ghIjYo80gf6(YO(_%X0HH4PbIlz1gp4{U?2eT4D_++c;kaqgrPdRFI37reqFs=gTSww)+D&>$I&Cvp7^"
        ";c+Yk-fK}-5wI~~tqL$AXJUbre#4q7-G5Oq%2SG1W*0pOvn9hTX4Lyo|CdQt4ImVBpW-U)0~>>qQuffx7?IPXl$7dwP|7TnXY1hf"
        "kh*AeCVR&X{}aHmc&CR78W2({ysVz-zwsX8iR$`DBok+LM$uRdIi>Oipmdj@FL|6Ez~U{^aJ^CbMP1Wi(@>;fyMn}KrxX@4=YerU"
        "AE(9gTCehX{If{merOo(_>+Pb{vDMMl5e`(MQIcux5-C#Ud2q^iz{y#T1!4~At{dH;Oc~ni59ZOMD*evJautU3aoI<;&u;qLXJ$q"
        "ek~kSlzR?~ZxaE@>t?|Aof+dom*ZbqXy`|$luBn#S_WcDnC4UIPYqfvS(x>G3nwwVf6@l-X)*>(2s30wbE_7lZ>mx?`8j_;z0OKL"
        "^^9%5rn-}WN+lTz4hZS?Kajpqy~24eBzprNHM6;aBEjRGb6$zzve^R`ogFm+c%p73P;`>dk#%3Ry3fHj&5%Q3jWRt>uOAjZc<r#p"
        "gk-i9<nIV!SS&%M9~2jI1}|h*Ob!`Uef$Br9yfvNhs^D7-&G70W&TSbv#_A_hlV&>kEs$vwpH%@Mzij@3e9CsqdjOuY@B~{P^g;f"
        "bA~B?K_Vb#SCz7O%jTWe`~XB(L!#rNNF4tl-Nqy(y=utSwPcqBB{Y*z7VSuP|AEM<KcoeA$@#q<F$^W%M~mKN7kdP}va&SH_`Ngf"
        "<DXTxE}Do<l>rEx(|lXFu{4&#O|t}~bkHA6zU>hBuppg7rxwkf0NmStVC6whHKZguk8XWp5?ntXvfRD}LqyNi6p7_8blKR>H7k-G"
        "&S+k8{6*=^;}{ywU=J1D9{d!Fb>;Cp%$Sf<OqG+SUW5&4Qzhu}sfn>IfaT~j@2O6a@9%NLCB`a3?(eQxq>(~v(Z8L#tgk=_Qs#_a"
        "-ug((##Jeljs;t?Qzh??zGMu3=sCC-rQXc;fJEM#?=6&KDpfGU6w$9!YPic;BsHjaG+OG3tQ2F@QjBtJifUN%aM5kbOdvwgn_;cM"
        "``EzFn9{zdNJI|ltyjGk99a2GSQChfiaCnhZuySM3S`f_%Z6zwvBC=1O0Z^QLAZZGz1^ECLx&2JyX+xi)mIgYdw@;-*!wcBK`f<I"
        "*5<6PEJ`_;w?1?d091}Y)q{+ff*P2PmEs~!SM;JE)7tH%CmTiw`iY}AYba<z!ee<;-xiX5<k#kb2h>*0VXJ=D)~t>AR4G4T5ALU4"
        "W*u)*7k!wy#VYAz)^b~LPVGanoMs1YgRPuL0sc|LR!{=+YSPyx9$h)f*oe914wk}TVS%A5qdT-)IM>xP5{;!~{P$9GzF!1$fs0RI"
        "`AM{pFWAGaA1|OSdP`T(Es%v3%|5<1s^<q9bK;Hs!TC&7g<?GMo5uF<W&_5dbO!|+3g3K)4Ta+wrFUDD?ydZY=~tIh(^;+X&3F!u"
        "iH$HNzu#9(0W}wU4CYh<(~)&6UH`!Z@iaOpLOw;KsaZ9wG@Dot#_PPN*x2JagIlxiC{ONKk3e9cXDUyz@r5?t@sb!5&vD_ApJ<)}"
        "19<CAnOCOA6u5OUM|<#9fu7xzKt;|QoOr@Dpb_P4%(H1UY|vM1>;a7kq`wxL0OhjMKdi6={Y;atq4cmlNXI<44`V2ut62^De3P#i"
        "ZH#V>ZKX1?@~~HFuZZZ>r=NdY5DB&UD*nddA8x&UAt8`^r_6A1U!)jB#;MQ(1@VBMg5xAD-i}`=Wq7KgAMm-6zau$kkQ<4SC_-z^"
        "(ih}VXgwW=H-&~u8!(|%uKTZMQ;R|wS~QC>Sddw(yKPz#1as#+6miU!%3tFjb^*z(Oww0<`VbW)o*Rvw+q{?#twaQt5QyrR0`#Z@"
        "*f@#4h>`pVMa0!C-^w70ZU?EcXj!1$pOepO^prNeDyPDxl9n_>E{vMlH|5_JDv^EmgP>olhNz}6M*$>fQpYnom74KE+dq+uNQqez"
        "Eo<8IkO4D$p6YRkSz7)vJC=^s43)Yv(X3pM9rxd2NpE+UdlxPXyef7F6oQsY%Uc$zK;Kff)r~Q*Xd|6R&cXaSKR~jGR6^-|G!En8"
        "YnUFFiO9APh?`5rB;QhuyhlHGa6>lshzL)R&MlWv#0W7bgL$rVweQ!`nE;8-oVaqXbk<HGnrg$4pEkI`uZ>1PMLpG$r)d%~X-V=x"
        "<rmQv88o3D%@6Bu9DpS{+Uu-`R%$)kbHhGjt}V1`CeI&=tdx0b(guRyJSf~V>i52T_0BR^$H-W76XD1Z($IDz3`~{-Wz{A!sVSpi"
        "lr76T=Cp>8doMP$>$zw0u2TBP#_WST>?Ir;>9yX2r6NrPDJgGXDq4=3Mc#Yo#)zT48AAufPAn-CbBwDz?c?dl1(ldI@Z3oDK{l!s"
        "Ur^hAjFs&ITbN!I_En$6#}Db(obiw`g@Y=OX<3ACNoE_Lh<ZD@Sul!}Ol`emZ_;=YKYq$u0PC&9gxyLJE7I5Fdqqb>@~tJ2c9*%#"
        "I_8bLfZ=aXm~uM#tcQb(_*mVD*6SFcS9W#~-mICSGogAZ*j#O4WVclX);&;aDgKa+CK{A0ioWI!J6d=4jsf@4Sp%z>xp;bw{NX-W"
        "S%nzyIUe0h2{!&tl_C9xXUERO=b}~Wu&5@93RF1K=<m^i-pgp<1{W!#iQWX&qE~T^0t&{tPjuGgrtN@`e*bVJQXP}k%uM|H4`}UG"
        "TJ_n<blt{XAnQgcNZ)iC*Myh}X?SMS2DAV2MGJ=3ER<t|J0r0_Xi_`}Otpa?a1y54GaH{71;E_b?1M1(%06obh(8sN@%~^tpLKS%"
        "5af|P_j{geHCG}%N^gfD2}Z*NKfgdOW1eHPHmRGc;uG{4&8-A<upHTXV8+cO#3j%@o{9hko7TA&-tGe$Ac|*n!2wTe;R?`^(>|pR"
        "-R?B{)=gNqWaRl!)3eG4l&3GpH{S!e$n|?#`=H7q5jE@MD-?Gk(ngr`<MPJr)}JAx%rehz)t<Et(z4gMi1P_~F{y|>j3yovj?>P="
        "ImM$tjej7HH~7?siuA^oeyta(gNLp7S*UyIH#Qru240PD-wGXw<Pgm`(7T<bv92gIZ1yOIQ1z54JD-qB8;mQBuZ!?F$f&s(Fjb9t"
        "B<(I`ih6qm2+zI#Cb<l#YCL-;QS(tA*rO)r@@F}-+hws>oct_WWRwpZ+I7vb$t`y}Wf3$|aGuB#`tOeMAmb9M|M`|9ot%^_b@skN"
        "+tIoA{u%O;s}eDROf#_^ln+%NNoc`qyVu^oLHk?GKd6?@3`kZUk_bIf-!WsSk~p6DInjSIfJjtAoXg|>SuvX2nvPooF54{N!>QcA"
        "o6?Ku2-h*BR<b52*=$xt^--SxPpkDf0V3;}*Sw6LkIk&pa9H5EQo~lk0K-X18wx3&lte_2lzjNZR)WgV<M>e)gqhsvkuS!S9>x%d"
        "Cql#Iaok@IaOEoX359%)Hol}c6WKjeEnd=`?gIZ{ro=z|o)w`(+T=#;_10v3r2Y!E!%4!MFc(RZ;wU(#+f$Fh7t&_=hyRB0^Fa_%"
        "C|Tv*iDhtOVP0`To%)L?Qv$>E1?K`tUE}f=56TOe1UsZKx-Ru@GuDa|iVf=}eftaEIuYijQ#}%ZsHUXYJ)o2aLWnc&a_w<O;^@s<"
        "9UJEjv5V>@^&U&wXE(G9hWCabhkCr)LLbrU*w-<XLRJxo{T_wTbR(#Y8UvZG1No^(JI2>+vZIkvn1Kv@vpi+NNAg)YS2)iea3a5$"
        "Mvg@O<Kr#t1C-ZWD?Vnsn?&oy4;JrHLz2z}(2+?dG}0Rb=W~Q@Y0>GQ2mqpcTO9ujG8n}ZWu4b7`sc{d;)&?G<A&WH!n~{3qKxdx"
        "*bF<gJMx3b^HbF0Aq-3$<w2WxC*9-AF`%HI)HiOgT^FJlvVnac^4|Dbs>!i=Mt?W1&Eyz9L~CNY+YhH#u1k4jj}2~q8+TO3&Rg$|"
        "V4M^mBIapb5l2;=&n^!6ou>B&ET7{#q@9lk*83OL823`+z)YHzc~6Ziqxn26<e}{Nav@TEY3B<2#E6=<5mmS5IZ!xZZ7o_J>zi`B"
        "_`aauh}Wg;-JSU#`+!^=Z|k^dkxHJ*^UvEj`d}Pr`Ne-H5e^d`PgTPRXJ50Ip(Sn0i<WA$jA1NRRCh%b+9@bOS+!cX-6j5}H{gTA"
        "z&03nMLey3+3>cz!`iEqgw_|xuv!llX1rWCWHzsW6lutmpLI(scXPv90$Vci0y-bNnysQYiEk87=J)v865Q=c_gGy{od03jRHLGt"
        "@R)A@Il|#f{N4p=tfF?GYKPP<xhrqrPrv!Q2JP2fnLXH0=|M?-wk6`(?Xf{cw${}`E?uVfU}_&tjUDXVR&_llk9=9li%=Ix0^=*h"
        "P8Vhjp1BqWP~ZkRAc|mIK|1E_*Io<l@h8oYOCx8L>+l~5D*}2#(QuNV(#FMkN^oFh=mD|6aSkJR=#kEJ&Byp!o|q$4mQa}$G7OZo"
        "tZ^LpXkG57*M7yu0QB;J17S7NB0~;r9(l{TFD3-_n;lM0pYxI&hcKJ=+1d#x!r#zB)tpuYozXEJ%?@~jnXfu`D`JG&RzbUCS&^o)"
        "FwaCOLw)pfDk?apvgKi*S+&Dj!#OEZ=g`jKNAZ$6#E4tjjlAb#61<fz=#t;nq8vpru4xwnU%`>+#`cJ6&HjfwP+e+8Z_5*%SURH-"
        "vWd+m&X^TY^?_-Gk<eJ$vRjgdljBn>2}(RogC=3H>6kpo<}OB@k00o$igBqX#Zcf=M0?qF&{EiDv-*bDzGl5+K*I4gUW^&m5}adO"
        "Z$44S`q540v*=NS?x;r_H7N?5S6jgg8AtQ@IpEMcOSn4^EZ-Eh&4w&qq7|E+D;;z!Pv5<W0a4kh(wTCS?3-xcyrQ>&YMX^J!O~`f"
        ";>4Z9Y7!jw`c8z596PR~{BndkQyq=o%x2Sjr8nu%l0303okpvermWxKASwNyBcc&qSk%x*X^#;xx!c4Usj>)7EoS4y2F}hk-yxL<"
        "828l4eGeJar)$rKs=b5|t8hm@C8*T=NpDlq1KFQc`LJo7w3&M<+NxZ$W(h7gEGD&xorKERr)L}Z3tCy!F&bln6G!^1lp1WjZ1Is9"
        "OH@zvfSJKG#9~nAr1BNRh%6>UF!|FM`;QOGglI&_nI`h(f?+(y!xjEodsoO98sg_l7b|yyN{6>$rMO>k7A&2qF%qbf;4b3kePaW!"
        "W6gkmv*h>@nP`b{7eGqt7$`QA<on_q?Y<Z*YCf2RU96)ty_pVdcA+X|-^jb|ycYXH$7t{@vTj!CK*y-h_*((p1I{L}DlJ_e%RP3g"
        "bMLSN>mpOdU6|qGEXMzKz{Je1W9(v{(LC`D9m+w)RT1Z#`eh0-PBLi|I!<yD1#GM{-35|Ooy37nz`M~2c>KMsSA%t0j->6Faz&?{"
        "p=rYA!x)CM%+K~>W9oc;U_*y$WF=>+)GtIRx!Yp!-{!N=m}nOAl~4Xo2#G)@!HA=0!zL!&S%21*D$LNKDL#uwuUW8Lv8|`(i7?5o"
        "7E0icZi*(wW58rKjckE@jv@8Rg4(bL8O-sTagU##g_CI*GdSaVwwbkbnP?X4&Yh<GT-+^Gu_ar$20bS1@+QExXdGZiTK7Xx{K$_t"
        ">41qqwUyFCjJj-_VXH&N(jUK3Hf5D^4IA?qbHhI_82r;S!p7_wrb`h=Qi2&iJ7uNoH>W^7GO};F#ws=-GBl)qEVPc~QpP4;oz97*"
        "%wN$N77Z%E(m7YP-xFrSG=EO+(y(B6PA7_?Q<86Ueehlk_SvS3@k%O?W81TnYK$%^km3pLHdcd{H5k85T4HSbE^yib1^(6>B&lh&"
        "-oRX|xx0OBva)2N0RFbA9w~}Y_Ntu4psu2S@l?r^$T{v9oSu7hS|?3K%%274^l!w3whH%-X!xn8O46kE{zqS^a>_9(_qm6lVEJjU"
        "rL3sFH)>{{KC@y01u;9S{2w}VwW7evH|-du)tA^fELGmRg)qF5FZ(_~g>O||d%a&^gD_2%L;*NZS>LWa)Zb}VH>(3DA>O;ShDTXy"
        "|FCvG&!@JE1SNDd*IC_od~ae-Yn;9b-b>2Uzk8jvr3DG2DJYG^q+_%<c2H<q*{WYi@jq*GbM3^8s{$kPN@g}}=#}T9&N--O*5TiP"
        "ZzSc<MH|;i29C27%8uHx!l<2?i-9{v!}Q<iIhe)D^M`}H^>j=xzi<Nh2`JZ-$H-{w<fKe`6Lv7Umha{61M-KHu#Thk3l6$GEYTtl"
        "8BzBG9eFwi3m*v;=<-!`?8}}tGlWF3ZL%(5a7N=Wi4(I_@rRbDDgO3eqrtz+fm$JTi~Ct)&={MggIDugB-1u%z@*O9)OmRWzc)L0"
        ">I9Xs$E6DSN@Yb(F?t>rF|5~MO+xga{Sq3dqc_xO&nGZsp78K7#Q9PR8uN|2(411rix!1=&;80J8>~>pE_0!+|6!EGcZ8iZ7aZL="
        "*Z5OAU8szDAd4%k1rqa->Sb;?jM}Xe89z#F>&UasB{{xaVJKxu0B6ki)B*f$YNmV5DZ(VRvU`cW{ANT-N;H~@heCq%!stt&jiumN"
        "8Z42N`Wpp_JUQQ@q-Bwi<a_EVMo@`X5vn`VS)F}kv`AWYcR22*2!#+8jiQU9Sm;Z(5{|W=&ULM(3o((fTMR%cutK;UKPeY)Y9^>G"
        "GFq3Kk(axe^`ncGHn0)MAAevzxcgs*v{}U`dUo>M1mAcXE8d6e44a$EhmtJu9b~=QZsP8lpUX=0w1!PO8)!i}!)CfEEV_KK!B}>!"
        "CmTE7?XdiL5li`jdI8d49hi8HdD*c_afwofr)ky&n^~u<&TmFqePJt3r8r)KC&VyoJy-zXK6c}MOE2u~E<)Z5krs2h)oRPKYK8dv"
        "$)K27E#INs{>{C$7EAP(*1;$6#+V%C+X4!;kY77HM#V61(_=&lKI&mi&?Z?8{%t8xwnGNQX21b<vaLqqfU}mYOgk?LS}eJf!W3W5"
        "tUjQPnwbZwkyG%1M)pSSnO3~_DJmYOMZbE2t$N9%-G62>-@O8X>8Ws_UKq`X6nbX_{Vk=o$A+eCVJ^aG4+LMWSs$44hp_|YtIR|f"
        "N>5rStrpswam>P`WBsQo6qIu*8RM#I+3L}tNz0P(iaK+`SAYSAlXk41$&z|HoMpmPovV{WGf<h60jh+u!yUHSGD7hd5C}~57|oNB"
        "vcbUTtt97++($-{&erlvDh;Mu$Ju`XgB%0E9?O!Go&#lK3fFnC_H!{<J9*&bCa>KL3w4$70pu4|i2trILQy2+&3Lz_-YgaQV<vr}"
        "#|iA|M=4<_)aa1!gUCjfWM2UeOuX^?82#y!ZxS4zt?a6}UFgSaIAiCWg)*BUDb^w?FRQ2WyFi_iQ>We7Y&_Y;m|RaAyTA!iLh3Fl"
        "*ElV@m{6QE+C-3ZoKlek_Zy(n>KFIXQ^s2-L_OMtbpXAzd+<2*sm5Bie{Dv`Q(6s0HB~yk6z1u*Z>Bc;8!x1!O0~w`vEpOgF(&7|"
        "-)gC@-?5tOCr+7T*;1!R+9~E6JdfdY%hqQkY2o13NOhvK6sYh7Qv4^`e0O(UmfK56*mu&PvsOcPTuxO+X$liRq+L_Tf{a4QLa$qi"
        "pi-onf%}(@$nnBfP1pcC8k9^vOM7%%ZK23QOd5=zf5Q=bxIYRIKgLk%g)VePf>Et3DX^U{7ZgYTw^$Mw5~jaX#S4BFop?3Xa<WIS"
        "o>^rzF&<1v{kAQ!<E<baZ!?4Fz$XdHJrC004@{`e4nlaj(QrU`oUQufe=yTFbHC}hf!X@!UaO!S>RP7KSR@sB|A(qHCEvs}P81{S"
        "{FqN71)`7;czhnD6dT%mqs%C|e8Ot{ly(Y^pU7j36yXRkAw(`)C1>g1iiLUA;`sAv@{OenrIG`LCa7S?{H96qtu8=6Qo<qtxG-$*"
        "OC`04@ekH^#(MHyF=xGFH5EFU>H69>18Pu7OJ#&<p*l#u94|)lX#t3Wab8qmhTJ*oX}>}LU~bk5OR!Z|M!?b;Svc@9z?)eVDw>ZG"
        "O7DIg{OW`!x|1}}Op^ak{t(p%LOO+(=+#hBnRyXUuhz{MBFNB*Hr~0_C!zDRuG1Lxl=T&?H&oh3y8FtXRUk4tMD^2QEA{5rVx9L^"
        "Dl*A<yONnKl+yUgVkE8Hq0ESIXOoVyB|sF)03iy55e2hMr$`9Wii!N6Dy$%;kO8;T1x!+BkQW5U)<G(O{^-Rg!;v}%r+Qp4keRz#"
        "9q)nltcxa+0)_0fa?wXjD3w<a6$?F7LT{H<F1_c)jz?m_c*uXSQp_LL1uSn(*$jkd=K$0~=DBXsXQ{FY?9F3UW@O$jnXSS#>WdL~"
        "tCUUx5rP9ZAUAIs(@jb2XK!UGrh8|y0{-rX@j+hE1({+?zx#t_FH1RT%p%EIjF9LU`?I;e_3CDzLk@(;3nwN(wPMB`rXks^;G(qW"
        "4?v=|HYgZ5D9_$U4=9(BiXuj;6T2asIeajfp52%)FsU!TOFuv`iT#eu)F84ciGflcdzeN{CpY;_{Faa75R##KH7G0&;cF{h$`Yn5"
        "6^VSDv9lHR*kLU)H=2CULkWrEI~C$g6%-`W+QBuL&`IUJ*@5jHM!MtvfdG9>MUH*LAOl&qJ49&51AAlBVG|^!n2DUtlxrd}xKR3D"
        "Jv3r&X;WBd-WSD3V~3>+w_|;Jh5;<m(Zb$%(sxMl#1uMHGd*w!`DM;A^y7QIWErq&0lkmXOOvIDp|5(hA>7s~P{Gmv!B)`X&DVO0"
        "6Ck9Q%s@ZxLdn=dS$P3%PM@{Y1$!ZbX%h1PJp4lyvtVEYxZZJr7jW~FE@n^rWy40nZFH>D#$`;+#(00O#ly{UPoJzEwttPWrB2O8"
        "H?Fme8fyn(iz>>qW&-4Zb*(qTh1J^1pkXcOL@|fre0O13ct9BYddK1Kv}5PjVw#I|yb|qJ;e*GbY>cV^n=wvQ068s2XDIKN62u#("
        "(ViIkf+QezOYJipFxXL%P+%B?ipx1N#FJOEad=ROA8l`O?X`X}S6)W$<XKBK6~z88RP3KlQynZeQpRvy_61_W7!aY^AQ>U~Qd*hK"
        "`>+e>QJco{{-Ao)=EMEYhL|8F{<oGa*ctPrFygb0gVHdq%5=>HeCQZ;8aNX?k$O#1MVN^Np3~8m`tei^64SJpTb!9HO-3uy!bD9K"
        "y6q1u`J{^!Ta0i{<jN2p?>8#3yExH&bSy9EZ=4D)4$(QK&ldWu6V2(!L<?ewe`HpB7gWl385c42Q3ZC=3N!yJSg(9zrtDlFP*r16"
        "VA%N!j#-FwaCPe_52gk0@K6~l+&j@ZrSa(2>lc%2H8#(c``+q!dcPKPinXSu>a5eC<1s#XGb8kZs{E9JxxXlcW}fW$iY?CLW-)a<"
        "#iCb+$OT3VWo+#yf#tpNWL_IclEYI^GY)i=mx$KFEif1HHLcvqLK~JK)G(`ir9N^a-rNBi<HkrR>%He<=y!mG+NRWL{6>I6RfA$s"
        "cxs@6J4Qlf3(V|e@2LXmUgOJ2)H!vLMlTj;bulv71U0PD(~53<XFR*c`eq|BI{U=p_^;Gm)FeEc9T&n=rR3PCdoL!rv9Yg)t*<xC"
        "RflAF4u4+tp_FQOR;;rEyp7i!b-$)e`~ynt`EiWJ{*Bl@-KWu_?Bzg6(2ASpUx%^J8u`N@kVEV<k6t<|&YP0<tk`g>eh)_!<ALCG"
        ")-nhvYhoH+@GW)NA3VCy^Z-ST;yng{@lu!ys7~!$Hl4)?R}F_gtW>p-h6TDpXPrx>`7l~0Kr&_$`WNISqX{7C*z8M2vvC21^uw55"
        "{(#f7MBiK7g_8pJbm|9ObboRO`+-;u_ZugR0RjHN(lL7n$=&#-lzBCUd2cGTMW;ayK?sgTuhRnzmaE>phqdZz&xdnSLmZFtq=TXF"
        "aWv#+Fk~D*&qpZ)=*cMvsLa)vmyC9lLKA0o%$%bHw-L%jbLYLq-E06<?w%KkF;EgiC)Ghw{J3n+h#p$w;7Guf>*t_kl1x07(Cj$*"
        "dOsio6X%RY|EfF~Ydy`EfkC=Nd>#2!RbD+&J?dL%s0S3M2oj`C$DHph6<^rlVhG=}%Fd+Nwyv}Ke@8@|PuEz%*pfmzv}5PXNpS2D"
        "_dbB`{`hOnI>bbP&b%k{0r!1^q8MB5-!NPb%lI%^fnH<ysG!p>EMe7u^C{IMCXHkYYrK*MLi$!@c?|a*Xy(q^ozTQCYn(qM$iv@B"
        "2L(FOsvqtnzOb)Nh(eHFnj#@+_n(S1*BIALJGaIKo03njJ>#Hr4QctAb7$ciD6A<g{||-T3@KSNo?Y4c2UbT9?S{?98&LXubfGs;"
        "78&11si5*e;Ae(Yj7Ig0HiXWBLV4G(g)5L5O*_9kkXHClQ8C0tmjcdtm?|k=%Ve@cyIHhF1DVv>G}4e_$EYC$;SYkC!rLjANU#CP"
        "gUt<l(2&fm&9IghG9yWXh4|5*Zec~&iU;ZCsV`57gVSLj=a$v<lq`CiD3!;D(V~Oz>K#xe#O>6Ajn7U(?33^U(yc<$3OZ#0<h0xd"
        "cUx@3a=}!xXylzs<=MS3!9sqYy4bZOUB7TFy!hxtWS^Z46IGOjLE4il_Qc=m@>s;1buC>NALs0eYt$Ukvyb{@WM9?TfaF1R`e7q6"
        "^79?KJ0_XZw+!=TlKiYuglXzfrmEdUI_5+O8HC;;`p<!Nyjg5Q)IIkXod9_i<GBVF)x3@4*)gt*K}G8r3S!A-fEg5}nMk*FhRk2t"
        "hmlNNlqzJZJ0S$VI;(<9>zzK>5#NfQxpOdU`>L?Zv{g$pxGqQ>PQnIOfm9J0pKaG{n7s`E#1sj&NY@{4Rv%#p?3Zv;G1~C5&b}_N"
        "jX%gnHS2W0V$1}ZxlWLdt=9o)RW{-2;HJ#!5oHm|zi!=OxjGm$>Pf%f;ASbI`ofM7X;{Ztq8Dl(7@uu^s!^VQrSkTzfH&1|5q1~q"
        "cdJ!vX3{X;xfk7W(6JV3jVlTrmikW3sM?Y|^+^mG#xAjC8WA9K&{#?VJhHrVNkJ_mg{e!90Y=U0C4q@Y><RN5=N2ZLPD7dJvE+)F"
        "vtaHmKNxxWO{caBxxSWaO75EyTq#wVy*}l;f|-D0#*`i=UNBC~t`p&F(YBF17j51i42`^MkKWUmLoWWJ+FwlDUFLB_Z@IFVylbhe"
        "0H?QK!okxSTBO<OGLh~Um^VyaIbMIIgV8O+i2Fj)a-Oh8^lJEoh{;a{B%6E1s2I8vY-B{WrM3qm|5TtbHBj<A+Wx^nb-eu4n;u4k"
        "vS|eWSJjy=D5@k;_|ar9SyWaLDMv&sM65;%ZM5y4XCELlB65D;zTGaE8Ou4}K_fFvLB}P{dH-CZnPIG9vDkL6jYj=~X2XDJbhp3c"
        "2PIknC4SUS7R?<Wiu-J*{s>7Eu0hG^*{>EJ%VhR%QlG(?n=xTjcg&zD7aJ<jL;Wv|P4t580U;tsCpnSINOxoR(HAQ=%;vV5$a}!j"
        ");jhO?L9P5-X_AS)RrgYvPSJ%S}~0b5)TKT=hcHlnZ~2W1>NBAR}ZDGg+Vw@7Gd_yBoXsSV87d%l*W~8SAucgGHD0a6Zpt67cS}2"
        "G;Zjas7}K#_>;)k6-KZOeK6x-OjMeo9s8>bNxW$+e)VrWxMsgUTMS;3-pN(K7i_Mms~K9-Gw)p0g<?aj!Em4Q6q#x6V)%iAX}6KS"
        "D&83SAa%(P9;yY06GLtVMv<Cz5BgqK*&T4?rZ2!sa4SQ#?0hn#HX!^Med6Cl%o&+v4QluA4L3w(`M%|vdMsC-l%81nn89axZy%H+"
        "^Mx|^ao7{oXfhZFM4tX4DGkR{j?yjn#AGp$OA0}TW0rQh+@NYgO17e2%y+>sohTJT+R8#PElN<4BMQp<mYF4Z8n6aeQ!}tL%6RJJ"
        "^ofSOosfsHPiukizav71SG$N4Hjn+%$2#%w;H9CyuXk#{dShsD@YG@1VB7cD@&WPGy0yHeqx109iFe}$W@%Q?0ZMn@zh-Z-`OfFy"
        "x$94dT|fdLV-=tjpwNS_MkGDp)4St2ky9RJcH^hAqF&Tf-Y^2)2#dXIp@m=Lm*ksI_^6Ea3eLpLNizOWOgk2{=1Ixf$XsOTb6GcL"
        "{it`zP_7~)bWVwnx1Q%(O(7Nx<-x`#N{~FEjkU5{QerD2hsG6cTxuG@8a#N)9Y7Z*eA}i%t;hb4ql@k+T*c(ac0s8)a%<x{_jpd6"
        "LfE9RJ?$iK=Z-4m_mW3VN_<qPZ1hG!J5o1KVNx&k_5L4loF~}-UlmR<yGmRGrFGeZOF8A?15vy1DaHUez_K<9-xNQ$iJm*kqvF&{"
        "^-xUpD5-bGJfmrX9@bdm$h^;DEgVy<O=_+9Q9}I4seEujE%(=_{ud50rH-S|r9;0}>&*rUP0}VtDa}<5H)Mhzs_%|;c2w%d8*|||"
        "D95vOzhvW#xNp@Cz4CE(?g2A@@LtLp$#7-F1x?dCZ7&N&kVoy7p0FJDP=PnfS??HwCRgZ+X%x5Kx)fFZg5c&^^P{$Uhm*OY#ewm-"
        "mA}2|K?;?cgokT`7Kx`eXvyn)AnM~rO{@e9XFjPP`C=be&9I1vB6}~$t3IY`d_fJy>A><!rfc^y`%VI(*K~8i>JFOV;pEGHKB(%{"
        "Gd4@h$H~vo-~#<~ReA3K$w{YqCEW$##~ck&UmQa=9X0xJ)L=`xlxrUVONZ9$*BPD4`4TJqvmXeVThdq3khV45Ld#Qj8C$oHr;A%<"
        "JtW{w`DO;XRW7p!p0LUJxLLxSFUc{Yjaz=8kse1n7HX-Dp?V5v<Jp=U+KD%@;M`&&X?7j{G#<8a%h?}bT8vtchlY@XYPj?;22IIr"
        "nAGp<C^~8Yh_TPZn~Ttaq;7ugX+`f{9zd-dbBb^H7krsYOJ-qDgTS35><&4R#Re<ea6r!MIl^K?ySK4BJPqIJmCtTppXv)7y}4@T"
        "H(>RTfQw8P^Yjo$w^{=#VoXqZ$$fApIZ^k4l!HF2=fVgi^HFv5&{!1QwC#(V_p~;i9)Dv|JCJdmlwI!x<OpGjvg5DbGsD<)1W)k?"
        "RyD>U+0AKt+3GJS%r1Ha5fb};t0xL(w`;{QIb%e1G`EmC{HgMIX1>C@o`fhX=ys2NEyp1egq26B5V&70_-uXrW2cyBnd+XMsvVv?"
        ">haggsB!8sv{q*_Kzu?V-)ME8TUSB<M(56t#!}2Ub7Y;A*wY?PpluzFXx-)kPm`uG^h<=aNyP<anZAQM@2m_#hNUw$9XiD9ag)y}"
        "F0*d;@ejiorUXd@g6G9?j@Q(4c1Q55ZG`SZp&i&Qej^e|+cB39i-k|WO7x^0ejGeHbFV{R=qmYm$#+u0FW97hJo$c916?Gm*yY(O"
        "<1efA?s`vny@S#sR!xgdwB~K4$|V!LRKbL4U&nd#L(T@C+sEyR^|y^?Iu}Lk<IvAHN};t%C@aQT`ItKC$UNwaIVet(7Uy8eS#v7P"
        "`H@(N46!l&ZBHH$!15@Y>w1sdF}-w1P@CskOL*ir%T3~YXFhWn3cw<Fl@m3^FC?i2(Ndlhk88GG%h+el`pq}>r{4-POV{fL;xTW{"
        "Vc&;PvdLlSuN!#Czxn=$KW{B)Fm6G=f5#;(q5bR`>A1R>)oWTH&DNhKe(+(Vya+M)x<<H&_ZKi~84-g$1oDkv<I5)Bho%@E>Kx=&"
        "gK@^*ncYL&cq+eEl+2LvWCk|KUHwf?5cWJ&gN3liVA)=o>U}hoT<fXuPHmh3p5)Zopk!2YaMYqk5`=P0>DS3`U`>2<nPZgLfk_ps"
        ">{M%njlCSq-}a^a_W=XNvZuU5A{aoOCo@A42Z%E<Z+#lz(di%g%+8S0F?Gd87OxEouc5$LsvSh+%=&co3bC>?+cqXTtC}vZxGIxs"
        "hvJnsPZtWa_-vkti(}~hJw=n76tB_kWktRG67ZqyXEq8Ytl|Kn9K(UXdh_pRtO9}*B;@(tyD<?Vs~m>L=0q9sHeIem56BFK(_i48"
        "HyBfQvTLUlJOWxSOcv@lM2%Td;MGEYFrPh*Z%*#+-x!Eglw3+99d61`Y@r523F>7gw9EWS94oukJIFEi_0%Y&V3p4btX1q(cZ>#("
        "v>*@snluY;gYKv&zxbzpmYvyVA(Ai85OH`aV(`lElg>>(517w1duXU?Ic}KTn3em%+pehYO<*Q8Twv?H(h2D1U!;FCjw{&M?3}0}"
        "_kf`vK(lbDBKOT_x8ta#h!-0nVwbM!;2QI(?x;sPCOehYiDn!Pz1dk%L@h9Q);wO92Lh@j@>-z4a)Q>hiR?LFY-p3tUaw(NOQ?Z)"
        "W}JpY8p?QDhTdiZk3*KvXM^hWf=OT*n(^Zuq+-<a9ZsamLfZKVHn?jDR9R}iDg5S6&J`2Z{01z+htg4_i;!}fa^L$X*OxX(bhXkV"
        "R&G?KE&kxA6IVTg!`j2uTka_s%Qt%x?#}ZCO!L-K{fT4LZ#mUc+N5+V%-FG{HbHK<`Iu82xS?@%APcX)F5xN|sV5sOnEc#dm!L*9"
        "hF=!NXY)8Brn8&<O%_<8Xr@6LXDPK)G5ZtjmgScJKhx~#kn!2m_!iu2OhA=LJsY3c`p#a96S~fM1k3cne-1}Yh}EF9jY!?3o;PGR"
        "k#8RQ3LJUIkO$LqV5Z!sCml*(`re{3F45-34Im$j<7Ezl40AJo`LLC5sspoEv1Vx7y9wT!Zg0^rF1t+vR7^he$^R1x+z7sTn2Ncb"
        "nkbyWtu)brbAF~LG55j@<SHp=5OH<-)%S!rBE3bay0_yJB-v`LqE$}#+V0I98|nEYP+*<g=254$LXZ@SeTUkzrgK!=Kf?v?8)yB$"
        "9H<(h+X-FH$pxwUr~-jpp5dM5!F?Iiv%`tvjQNYv8$;PT>lROBv>)F~ymGoD*$?{RQ8vj~DlI;30;z|I;O^i_6Vs6<-I5-zsWxmt"
        "quGq7GQ=z0nlnBw<FGV8gSK`2VFYF^guA*1+1AfiOp58&e2X#AmKX-~jXzE4a|d+&{^q7Ua{J^R4ZBVil!U0Y_9S_G?#F_e4nZg0"
        "aQ|#7LCrwNy1R|nD<PaEwc!;cngjjMD6mf>0*k8lZ<4obp7j!lMgS5#mAQa>F4tNU<hcLIE^Z_w&N~SejnAj>lkvBuD7%2H*`zCC"
        "Ev0rD;GIflJ5DfRdYGC!Kx)HC;O<rOv8cyqPp5yu2SkNGv=u22j+tuZZJLVfPoH%70kWSDhQ7)xyr#U!$2G*sO!+EvEU7h<QHLi@"
        "mc*!n%z-rf{zTN|RgSpT@Z=s1t%(b8M_FF`ub~6Ko`Y(lGV;=`1Zjhg8jOwH_;106V&fmPIG%qRH?7q-n5-vyhmDWRR@V~_Q@kA`"
        "se*LAF=1dq?WHsHn(%VU+<RlfXZ(hwBQU-GpJ|W4ZgPj_rZ}!E14ZBGptA(|K*V7P(qaCRS%k!NzP;rgVA+SKSN#rAAOC+;=;-7x"
        "N{UKK=5)Tvy^W^iP+K`K1fl8f7fkB+ketrz#0^&vsXwY-WDd4GTeU;e(FieGF5tD*>L>Q-akFJ{##{kWgV}LfLhBv26+eu^H;VhN"
        "uh~BnMlI@&%l^3TwtBWSaW479Sw1%l-3B($xGT_%7_BQy6{5YTtaGk^8$(xh3|*DtG>?A-NVTb8e|qPr2v%_wx^lzlPW8>d?cq^A"
        "Nj+!1j_Ggs%}L5?D?R+Da8VL>-w8VTP8#Q<a)Mn>ud-D$<BMqyA;rA?&ki;MU6nVGD>6P5Nkn}Ad-*{Q7d1@DWh$L5l#ttXg1y;L"
        "?yr9S5w-3dfPH5&JAMh96l+UGqYWDLktlv&(=S+cwjLFYtmd0q(yhjKMr<i~(B2q=Ipflk@!S4X3=l<LJ{H42dV@bU-!rv6yUpBM"
        "5f(_%t073+gXIV)iZL8QJA+F1{A>YLu<Q2^L)a#rt|d&iJ+C*;@N?ekxmMwHKk^Va6Blj|TKBOi333d}IH@~WR1M#@)N&~_PvV6-"
        "KCV9A$d4a`8RuN9JCqS$2mGkw)5o_1H`6>($t^j4jr<jiZJ$|d=uBOLo_zX5H3xXN`=kux<rxNeiT!|&ciOdSiC7=_Fl}8*{&pqe"
        "W=PuYUJ<Pjr*<``vsX%aaXMU~Wy{(=4xOtuHm;g)wPMj-62q8o)_=|(8*12t^3u^s{+$M*W+A|RqqjA1bw0H6fsdDXw!{A?h=!Z#"
        "fd1gB^)u)j{h=8;5u5uK<Kf`*pq1&r=tceU&HtSVvq(`^S%MJc4@0rR1fP}u`~lzT@PxVXG7}PIappbRxa2j}ReVyfOeto^dxs9?"
        "$bmG6(Z9f%N)voz|Nb=x19&U*K(SH%eBAbPQp(O!baqdHqfaC+tBH1|4CN2=O;7LUKOgkk7Rx~3k4A5S6!~exdA(F@w?IIQeq>bj"
        "QNFgw7rqU{gmfsjbr_Z|)X)&v=_ViP4409iWloD(jJH0#!Lzf2$a=<8eS3-Edry!XeoUAkki)%84eiQ>9DH4<T90@#>KGWW95o2b"
        "Xu@NUJ{H%0#4weTdb@jZ4&Zc-77DDi8|5e7&S`-6B6i@I3VH`dN45XEC`loig+k@+V6i=1Q!N*LkCmOu!*eEeZPA*PD>Cc)H*~vB"
        "-uM)~ZuXc5<_&k_Rai?NetPI~=524yaR6c0hA%>pbuo7QNSBfD97M({d&9U^+rQSd*pbaY4G4s<GTQy~y?*#KDB4c<QJNapO5)!U"
        "C+yxWTFqvmkg2gS9SpQAOBTe&_()l$VJB{QDTndsqY31#b5%=T8pl>cWJnsk=QQ1y&F_XXD2N>xJ5umI2?_1>i<V9vS|^*O9x9c{"
        "jJpfi$P3Ii>auy87L9?TutqD6ANw09bwiusjiy;=l~o(sKp6pOrG|zb>@JY=jf;5a6mXKw@MR?<sZsDE7*Dzv0zIKu{q3N6=Bh?s"
        "PH1hJS5JHfS)ucO_HV*DLUOt%oaBZ5EkvW(ARa^i4^Q8*WqhaY{*Ch7Nhfr{b5!>T+3Tym&;u%!hgy%^JO5`T#HpaSe3ND`#3c0H"
        "e&?uy?UpxP>MZ~x8LKT-mRdCZZ7Kf{`M}sE7h@HC?~b&2=oIQ$^j3ah?y}mMX94GE{E*){N&xXRToSdP(NZwpq%=xC&Y^T)nOV6x"
        ")8+bcxnO}Y)UYvp+eXH7lcs5re*Ai)QC9lG5WjvCv@2wvSz2cSU##nfOAoO_w|TliDL|I=>JKgjEt~a?Q{}BPnKr{DXz2%nL2e$X"
        "Gsfq7ze6)nTpdvnHO}8s1}x;zpCwG)gI)>@NSf&D{hxVDJG~uSd$IN<`ELN467N=fInbKzA~tIp{+0#ReEv~G@yo(XgEOHb^bL{W"
        "4le`G_#*q6pWv(4?}-IGt^#aa?1@*Hz>(jy`5IwkU(}Kg{hZD+x47)WT4IacR4<jt6>@N=Gf{f;IEbk~ef|?-k6M@Zv@-gc#<y)^"
        "?9uV`o8kG9F8Ls&@_l}R^ZGw}E1ZdP{0{KOP&EHa9J7CzS~MKD35;I%m-DGnDEwn+;d*jqK5Ufzm03xdK_h-Qp&5!NW}Yx#_0(d="
        "T|zOOOF8oH0@vM-vD}xf-#P_sBp+Y+7KVO%EAo+2(mhpt<i^*=cXDZWLQ1fn@p6CYx0gKAmhr3j7JGWt4yUUyG%$FVr9wMKx?n!L"
        "%yuS75*uT2&{~Qw4c6$?xX263MoE<mXS{qk7*euLshq4se2}(kB+k}Z`p%RkcgrIALb^2X(h8gJ8pJ#e<i<jjRSZc-x2+ywSv0cx"
        "|CnNiav+e{J;aO@xd&N)qpYm<DscpF!uEfyF{j4#^eP*YPmgCvg6z$w3KJPa(sxpy2!`A+sd4F4Y^*ckr+(%{?o+EY5m4bc(iuGu"
        "ygVNFb3cub@+kGcE2~79@0sZaSv;9t@maw1YxHqCS!zXLl>}X=oB&^&yaW2$VMLP83tXM6$>I}{e0dzAuk9-Hsry89%@em1sV4<u"
        "p`;$NOeZ4@LoaFCP;JO*d=zK5*qeRLc9xDZZH1zikKUdAoLR*+906Mpbs2u-3lfUOFBEkhZas#s4u=q@7qXc94HQ4)03v{Od%m|;"
        "Z;P8V9>!blHK7A5r;CNd{vAFbn%$Zo?W9%Ykq!zvE$zf<D0<z98liRx;2)h=hnj;$$7T2I55!4MB58*_`N|O+_R=s+6VZQT)XNhy"
        "Q%|ws)Atj*Z;UGEl>;Yz@3wo2wT9^Ep;#EhcYpYB<UR_7PlS9UNBjt`B$-0wu!MI0PU{fmUKSVGOdnN#YB|AC`X33x3)K"
    ),
    (
        "c-mBb*|wre)9w9vDSDJnX$3?}1W{RNA)<wDs=jAGKxRbpk5M-cS0N;s(ae}J<9OLhH$DD;2A9fwdN~QP)lMITLw6}-;XHg01UWV0"
        "Qz4e{jjk;9j(&4dr8fDF9~6<RRV6&{;m^#)JGqccXKR)B?iKl9uWy2@jlUy^+@o#|eQ=+?k>y$y+QobNMmS#7qLCZ&XU}z(#i~QT"
        "X+l$3S8saPVSVocymV)EPEYPlTw7w|e&`)6R7JBAdZXPbbHxI_X%9E`0$2Ny+QoDMF>}`$AHJ3G8(ukd@>!d1CzV{TK8fYBg@@Cf"
        "O3uh596DF19FMHQvDW#@w8#ar!(FKC2dvIx@s^%+5%Xi+ua@HnN#~-ya*-2UHzB!S$e#&ykVPU{Yd+22T<<63(&@!d6E`J)mMvng"
        "x8SiQ@A8#R_7;ra+VCM0`9t^={NO^C_s_c2dh-HTQ*vWZS2XRSJQiNKZpV*ok>5E~O?DLn_(qj;^9Sx=c<gOJFHpN)D?H)-ocPjY"
        "4=1+H^gN>Uv(^sDZ+ZvEVILUk6JEW0>ZC8*e3{t6joR&14Tlfn@J+0r4{}LYXQ}&@ek8ZUuUDe)P8Z;%G!G8Fm%yb>*^9=z7Wp*3"
        "c*Wrn)6J(@Qe}Q%Q<QlbX0Q*$x4By5j+bry-*gAu!;2+z6T*%Da9@o+>F}dU9+l({vV-{OtOvbOxpZ5xqK|Od$gbGH`)Lnb)5G1%"
        "Th_Gwh2bQLuUd6s5yfXM<GslzMJGo_9JZyOxB-3a_HhhW0zS{-zRci8Pr5=^G|d(tu6H%Id-at=F7T8R#aC;%Q87AgW%39|bF0=)"
        "On)adrNsD47V!|5Zs?Zq2=eipczCv@$l9@eP-}D_6k#lc>Wi#s-QHDgnb7B1=<>-u(hE45-I+19A<jb%)r8(o9eexf)ekqCRyXdw"
        "bYUl|QoMEW0&WZ2<x%U>E<VEU)v}BG#COWwHwImUgM12CA$j$wQObuOw3a5H#1*@Pen~DZ3bF5YasY46;`STzN(v`WxL%In0P5<+"
        "F6gGXw8L?Rtt?w|xQ*Z&)%W2>)5}JB6N@z7n=a%*kLF2elpc(?@n_g1WRsVdMyOkNW>gh=flM0A#y)|CzaAUdA){aD$x=~!?S0Yu"
        "XBOEm!{+;(GQ(8xWtq8{(M7bieN8O+wAMlwzTpIiRW;e(@kf(HD$Iz!EHCg4@dTbpRr2Y1hz$`#t;geR^wOSfq;>X%h2KeExuEBC"
        "@EFedP3|B&1on11X46?vS8IVjPbOJ>qDOT5JGx?9SMq0W?YuiR$G0t2(ew>}l83E)B}Y?KQlkpI>CcGQOgjhc_2taR+J_z53q7<_"
        ">TQ*rZsp0fc~uLmqe{WMhTHjyl}xu-`VgO?yM#;od_4I%Vm5Nstl`X!*8jvdg>Qjb_r8LqEATu<k}S^Chv7#}u2+|AMPr5Bn<6Ft"
        "sh&3Mv_qV{nXX0-y0Z99mP$OduGAV=^v+SWZ1Lg5WZLB9M$?F%ZQ;4rx$YHEzipRkr&9xYxVFM}RioJm$e|_S3g2pX@ISuyB5zxi"
        "&I?N-7IxZv!#nK_xa&Z+wVrN&A+h&vjvGm;<Q~ns^th2t!5=T(@gve5!q*$_*M_`p=@j~WxJlr7Uc7FCGrFiYF_6>pW*f=L&<JtX"
        "f4E&N*-_r$z_d2Da(V}Cac{_L9N*koTnas!0I5lyc%x$YU&8#)-S@zowL<G%Vcq<^mB$^z4J%q^&h38(e2wR$nX_o)c<ykmRmuIq"
        "gMQox8g744ajAtpbWL8$I$aRMDpI*X$6sjE7Mt!(*Yn+i-1VUvLIQ<tq{Gjz1zg%rI_U}iN6usPS;Hg5lR+8Rt#eODYLUjxCx&hh"
        "Z~HC=b_*}-$-SpAf>Y$wyl08fv)vo547fMb@;2n&WH~hXb_pS<rc0OKI^7}N<M5TXU=y!t<760z)UOS$Xdt;s#0*#E#rU#R$9=Q-"
        "?T_EV3pSNfZmA(&thj!%2Xt4NbXSdASqwuK-Ezt5Klrnca1twY??;O))%c@D+M9Q>m7Ds>C)$hNff29&3u@f{T<`Vs-D}e|Fe*OT"
        "Ca@rd9fM6AJbD`6bM$6H5{EO7zWmZ)&PZrjG`*|`?{7%3tsGi4t4+46j9@ZClSeQ4Thw99r}D&`4K}29ZlOjGQzn>Ft7Ghc78Rvs"
        "mZFm9E>ut00c^h*Cq`WRCxZ``Z0KkB(PWLrAv?HEt9<d)5C6#ONRL`ALd9iIdNQd$P3x7g_ZkcUsdXWSYY5QsWqr82F2TBOc=G0`"
        "fg}cHGJ}EF8({gul~hdLc{ESyKVj!~@Ph5kb5AVgIeHic=*RbTf`<=W{pEW7FRp=HyH6J3f2Rn4y3w;xOt+ItcAERDpoipl4xgv&"
        "Yb4NA4pm`yB%dSZDYmvOJZ`Ud`bri>W~#&@DcTUgdc=VZZufFZ+hv0;bh8#AJ9K(!M{=_<wluQH?%*tJ<;V%}m<eycL@y)w9=wGx"
        "OilNKc2qbi9o(qSJ>%EhT1K$eJ0%q1Wz|=w1;=tSg40EQzzcSL!+qecQb_1Qa_1<qQurN{dq*FzNGmzeF~WZdv5|m5F};??JHrMY"
        "@?h%gMWHU-@Mo59SEf%xsr)UMcEaAa7*NZ19CDfP+>n=*9X4|CY{8qoq_^3?DY1@sy9C3vmo_wEpJM+b{n6q7w1cVn3vMdE#=kgv"
        "f%-?-yAEv2=oC6V3%2uH2SL5BhrSGZG~)h6J~=YZMb0~m?kaJupBnu`@A{&ivLytkhsR*^sU1!8g0CN#{y$cSWd~t|c%yOE_!gFN"
        "WoIlF`*Eq?F2lz%o>DlHGi6TL&urpm%_4_=SkTA5pT&F`!y33J2VHfoNd4_bLyvVlq{0~HtprPS!Kf;)2h9qGE%p+&Q#Lj2gEwzY"
        "etUY-m5?Z3G+ZKy{iko_W3q}^cDOSQ2)0$;bivekuAC!&uo!Y96{9E1>EUe;4=1R*9A1f&8E!%U?06sEPsM_ghtc9%YbCkb_<!7G"
        "5<lp{7`A_XqI*;e1GykuY&0mQ@m<pFa0DRkCS+jRNnM{ya<%7Sv^z0aq~*0E=_N_-)+!Cz>bMh1|A$=7Uf=j&vOCl6y_CsnK{K%H"
        "i+h_7OxRx+-6OZdH!CG}V;1vSDh3NHe!q?B>VzGQYNj_=II*%LW-wbUhjlc`V?Wm>m;Al3g;!LMUTw&O;g}7{9e9k%Y&^Mt9wuFT"
        "=_P|n^GdOxre?^^w%i{NA-5l)S)e7iP9_Q6NBedgd<l&<27@96__A{E&_y4(K(x4%voOWI>DO*ply;eX@btDHLxf*p&ZLIVgxdI9"
        "ab9Z$SXh50$&lRD8AZQn_+?CR6WL;tYmiVXbG#;hdn|Mp0;|GUtXQrVfL8^4XU8+tV^7|kpx1+O5Ch0|ul7l=A)r0oJF|q?-xO;f"
        "w({b#=vE(+s13Q4c!@%WN>w7n<l&Hkg(R2Z8pqALpkxlL`y>#%q(8NPp-JRY&uR^FneKY{#vVE&RdFh?NG2cKFUXy<B9lw>W@!>%"
        "F+Sk>xI`D4#?v=bBCr=W?gh?5EMM#%114Q@F_b!G;dE&d4RTM1y3nVi7miYqv)~>E-*WFT%-h%^TG$o$j~vbMZ0kZEy)hmYilD`J"
        "sxD3}loG0lp5RO>*Z)=?Y@{NM0qi-%U)iJp>)^n2r*$xI9NzUN#pkh%DZrSHrkA_wi(-RAK9^YN0jqVte9)71@RuENETVF}xa&Sx"
        "!pX9@mx&Q%<P|o&?Td1}1@zD!9mfv0C&<LZ^ka8uxVZ0MK%8sWzS;r2pTgB#>OzOZ!@su&vJ;!!A7W)6Zqz&`?v*W-#h@^iFOmv="
        ")LOig8ljfeA)?-FL?e6`U7Ic+PH#AX4?UO3aTZROLaNRfBVA98)_~<(@vFEdxH7*k?EOjtzy0L*6z3bZ|Mgh1)j18J2g8xXK&!xB"
        "pZT}ZfQdGJPsd30CK1emWTA4MW3n39Tc=@;zmHxF$UQ1^R9ER{aC)?)Pnx%jUOur!{Duv<P&cTj3rzMpd|f7cO}GC?qY!VSwDxv&"
        "V9&E8ksV*i7gOqt6MeW?cY5Dok+*BsU@c7{*+Bkt+3>L&k+)r3#OC_z00%?2Y7<XZAS><-fp+<_rVi{?H-mlqVz9u6*$a&KQz(=Q"
        "Lmckqqm!_NBuLP@NcY6SBV#H$xc7Q1H6Osmh7WtCfiy{#T7x1Og1r|K^}!atG!jJ6HwTi+k14`N3FrYFa=;?pSr=G?%y}Yecu<AH"
        "M0CH96RkpLBr0;tkj6kM@dDZx?`@%~JP8`d1j^*vl@Es4euXQWEh0(oNT6w5#168L%x*PwZ8zZ!NaL_nmZ$t+N}86Y3>SEEy;0F8"
        "?KXT7F}znMJ7h8_8$NL!02tq;*le-J!r#RwF0W_@9olOpazjLm`1S#C)4EK*%Vy@<zBxo(!LX|k!LSs?Z(+k0@-n7Q{F+-z9*J-@"
        "eYoonhB)nQcL3vHUrQQooCbq0R1{<$>}a)k(|s+R7uO+Djaal^Mhzkh!k$)N#t=u^n@9FeeFd}7a&Zqa6F+74WaB9s5xXA6NAtm>"
        "hv3aR`R%9$+>R+F(+ei)nAF5iwgw)g%h`H69M%l;`mC@^%)pLqGF^HwaJ8P1_<&d>0Z>q3LNq<ZVRhw14Dqnvj{3SMHgSsmrK`Gw"
        "Gna_I4p5k*%gz?6eG8Kh;ug}Rl@PGt$C9jFP8WVXm<<|nO~$)g24JfyCs8tb=6>$t#WrC@Pa8?jaEC~$Rlpuiq`gj0W8PIl7y)Q;"
        "ahIj*!v$_aAXXSbN;er3j#dnH3U3YzB6&aLXcqQhYWgXsrEkvHD4JIokx)-2fE;wi3qA;q%f@yI%X{PA@)c^7gLPq8^i!5KW|gIK"
        "%1Z{*S+`%=(D6rKvM1r0Q-#Y54|=h*2rxZ?WU{D}Z<KXs4*S|<%e&6r5F=ImF1o-uT|#AbdTj0!1%N>Y8)<?WI7Q~Ze$dHS%gJ1i"
        "g@!|9XF=8Ks7fRQBNb2SYVIhwcvXuFEyXBlXbO8TfGX*mKI!-tx=3nCq&me1`Dck$((~}<GDwq_>ElZ6H5cw=Zz?fP;Y!SRB#9i6"
        "lG3ikh(75-t9$(lAKa{Vo7qO%&mi7lgGIC<josv6{jJ9~M4ZnW0+}mV<!XIfty$1$hyi3dR$iJj)0x{nmT$Oc&@v}ssavS+{tRyp"
        "vco!XBfwDX^;l=3Q01ZfN)^EZ#spW)^FLTt34h4L5ua7m9;+hAGCthk0bg{f#&0BZqk!Lj@|}iQr_=UIftEt*6-@G9d`wOwf#6dD"
        "!B6?Nw42Nzt*9m9gCZq)oV;~beYtja2XMwI-Rl}0TFZ%@4?u{%o%m48SypZ+vhyPvPJ-}r8e1NgJMz}Q;wuSK6(JopX9(?(Z(A#k"
        "+4wG^xN_=gUc30gphQZ}EREerx`^w>S3aU_C()p2>qKDqO5g$4aav-v&-)Jc`h+-=&{Q49F7i?Pg2%WXKHCNEQCYNLsSaE2O#n$!"
        "Gcuw8_H``v`hz{(ks?f^J1nk*nIP%e#XrTgs6J&Zf{bBNmeL4vSa?soIV%#n%R_>3zAQV4$-96QyGeacXp<PRPPewf6<k)_U3Vaj"
        "75=x@FXU>+i+qe%SLQ<FTMbx%DLYFD02eQj6s{*z^Aeo}MgiKdg<Hcn)?%Mr5G+0Xo5};JWFIeHeqGVjN)A==u%OF(XaYV;u8>LG"
        "Da<h5wWA+PLVlUjKB*6((zWc4-KN1RDZdplvK#B@6=KBNR}SdrJFnEWNTcZUAseEpnAIB-#e%Keq_LLFw<Vy4mzD6CP6_ot0n{<F"
        "g`78L1&^&#fQa%Ov>jMw&9vh!%@>APEbaW5{2zU7$$`$uB98~G=x_&_1Ae<6LN;Y035=U>@xvGT6CJYa08{CC@J}A*bD?<_<P5y?"
        "XrjNE*B`fj4N-I;{WD*Hf_{b0J0a%4-Qyg7G~&sQpT0@=p^BO7X_;6Th#V3j@E^G2k53PMi8^?*Cj~l&kb2?3naktDC%!<@sSIk7"
        "mClP$`OF-@umXeP@|R}<C)l+stW}3UqBm8sr#%`EaSni2VY{?sm3k(xq?zmZvidXEn}kN9@|QxWlm{&+w?$B!0I<eq*)cs9O8E(%"
        "?X3_50JMkAVsGVOuU|v#f^I72Ds_XP((w^gXcGq?yoFSLS#?Wv@A)-}F0(vX#3wanPs5^9Y$P<tkWQhl@-BkrPIh$1-{B-NGpscE"
        "=4jFcv#`MKsCFAa*f)=)gTTy=yI*U}Sk97uMJ!<5OB;9#;<NTsxWLH{tl94r;NFKva1vT26^e`Qbu^e8OTb>NGIE8M_!pK{w^4}*"
        "ll0@)SldlYTgT(fzZZ7^6GpH{qNJgNn78^BJVtfsed>b`U3ut3WKmt77mCM^Siqu>9<bk5QlJq8U3k>joD_qGZyt4h=}jB#s4lj4"
        "0U@X<u7B7gNc*k8cmdVKF&o_6c2Ni?&qSic;_Lf>4eCl$yeVW|2ST92zODl=nRfi}PE+&C{R^-jy!5)&17epS>7|#j*2*(<b955U"
        "mEh!4LRd6*i?wQ@^fOj#Yven7gm2`4LGh*iDnM$`F%FCwmq3Bt>$U5>pToi{KOxC-Al^B`x~X<#1W3P8Dm#E(wGp+*X0Ez4feY$2"
        "t}#UcBwgma1(=PoU@5;KTF=}IQfYFJ!e`XRZztb4rB(?aZz(}5y~?k8S+RJuHDHHadhQO9x4mwxD!?k~h+nI)-{QPmkRkv#xI?F+"
        "fTVb6)xdK+IGW$VXR)^}=RbE0airGQ;5BAJs}{3*y-bZN->F$<HxPR4xqkU!)iG<O0Qh?<964tQlLNKtN1eBke1$SzbNH$mB%Z_e"
        "M{a~|i6rA6&q8zjy~c`XuKf0t3Lk;%{w0`WaQmHy2(4UA?`KR!hCs7J0)w-a-Ty8ap!41vxrS#cGkrLxS1HybX8muj#VV`8_Q;4}"
        "Clf9(E-x)^O|kzvqrmjFwxkLy?2xfYTZ>&ltn3m33{`X>%sa%@utQoF4IVX`NjxsTbm<+~6nACme84=7JO`KEb@enT8a}+a3ndne"
        "@C;2>Csvp_WO`5@aMY7yHn3fWv`@>RzF^9Qj`g`FtL+NHh$gKx$lkjjnza#XgIvo!7S)ZG6uYM<bsdt9O?)xsDE;6@5)Y>@y;}Xl"
        "{h?3`DZpO8j5FuQNGxz&j~3oWI$oMk4(%8cNYyTaKYOHKH(<QMY8j*L<#$`grB)5Qn7f=kfLB@3sIw$e--qblr7cz!ox-LBt?{w9"
        "(p}X6z<W}_nC3G1nsJz1-zflYiuqp0LX|FM7KUufd8y1Xd>K&>mCvFVY`*m7K>=wj#9t`DItJUKWB1785_<OokDVA6KrLhNgKX|c"
        "{t{X_$L%lX-WStYzKuU<>@HuM#yg4^P$C#H-hoG9lOZUHI6`%zyuqv4&2ri^-Bn}0(4KQx5M6k0a9cW$CZrZAON%VgvACs6-F?q^"
        "s$V~0XltW1jD#CcY%Olsct&v2CWe>D=i7rNBu)lgf=Ww7m2p>kFNU`eq*an4Bg*Z7@#!8+sc^xyeJ}4&eBiE<q9kC1jFW$Y^j{yc"
        "g7+NRjv$7WQ&O-bED*{2&EA4sQi93oPq}wQv(Ul%+g(U6FnqK4wXHEG=l<;wCw~q;D}$4@ObG}>-Be=57};?jy2+=EGM>^GQVbHl"
        "evCMh;xqo}hx)83$U14Ayl1&{=e(&8KKM$Y9$BqGn^*==3^Gc#I>rio)<t)k>1=b7%Ed3Yli%#j#k9UXc|dY#$#(g(o+E%8^~es!"
        "QT*bK>Y=ztY(tftI|J4_U^kr?2~VhXWU091H;{b?7vl*pj5-&+1%<ao!u0{3xecO*!v(I#j#34OK=WenejV^h^A>=CG<*#Ez@Xoh"
        "Ngl(lI>cStA;Oe5Mx|4FRGPY*n(o9Ao>`W*53l|v;6Wdp5!V^`JIi}0{2)p#hZ>T3#N#8nGSov<+c^)P@#BXjLTqF3=<x*%N-tFr"
        ")EC<Ka;JBU>k)fUaGBDV8<0}MhO7<^(1Qf?lFE)LhgLcnnOiHsOz5<CIDMFsyS?-TCd_c^WfPcjneb-u+jBg$5wbJdAzCkIjE=1h"
        "7U`<BO2-Nzm3@T(P!%io2&yP=BfQbWe(?koEnmJn87+Bw`F0Rj$!%{Itm>P~P}?1wTFeLu>CQ{V<Lm<pIz58uWx(Ug1AFV%5T#i~"
        "{Dbsq`S9I&cyEO^N9xTT7S&534uDx|T<uoWvHH(-e;K$aBpaI%guj11Mk-d9SQw3@c6Eg0Zup=d8Hz(P{^^5J#Yod$LyApVN9qpP"
        "wHGsZ*g%W9Wa(2Q>o(-hs#rUeiuPQaLxh5nsw=kc128V#sLXJdDhAM{aMXgY-mtpn#widE<htNYXcvp_HY_}n?kri15S%v``>jN`"
        "<)yVFFoVSUH_Qyy?Hle*IqX(53erBwS;4ZBzev^KJA;9kuD5ss7&q%un2L2SV~Hx18!_#-<2?YtIFE})WPyx$6uzv?+EcQ~un&-?"
        "Fvi!*G@$fPVwKeZooh-x#<Z2+t^A&ytf@dji_lx$W9(;z8vNl#^Ei>7Py^fZq$zBQ6D``hG7)N3B?oFl>RH^si6TadTZ&AG613IB"
        "0N#4I8a(Zd(F<L_W+mXnqNNMrvFH9Rp*5o02~T7L4RMtfLs{}-7NkoK@)EIxR<<JT2+Lr6p4N`VmO0ACZ<zmiQM&$^YYG-Ez>XjI"
        "K+c%KXZ(ZOSy%t%Gl=)6V^E8@!Fwz0J_MFddoMbMP7V(21wdhw>7kCqoR?tfGTWAIP{7+ZQVZVp*ytzNU$k#hHC1`YrKQG1obS50"
        "1IKJky4op5nv%O<*)0)&3*?e=TSsn@Shq9_br+_XXBGTt`t$@={*)CHH&UC~OLQM!si5T8A^1`Aaz?h2Wy*IM{;W%}5I-!hJ;ct)"
        "WwTHEgMnl^_~5a4vdjW{oV~GgD~Hu7xk~xq|2Z9XOi4?w+y7-POty6dTUD+1dI4wKZrWXnAhXb`9|(^v>27%}^g!OakjQ@=!ls*W"
        "OZP#m@}p~eZ1)EY8jryrbd)DMv2wt?%fnyw0&z%l{3u^Waj6KdJo-~;Y9aM)AtKz#iP0`GM*DPr5UGdS2kF#sDJn(Uk?wK=W-z?Z"
        "*r+Gh5m^`^E}9NMaK-%sfA--6#CMLWR9{PU)w8Csi!a0*Mq`vs5o*<%n#TW#6)U8w)obB~f0or0j1wmw@#N7-f_ri%a)rpBmbLP("
        "!81+3nid1AGFd}k+gL{zNWGp!LWAG7*u&)#4K&lZu}lBRlE|1Cp%F1td5SEIJ4Aej8;ClGG&cIZW_7dRr^Du2#n5uhLcK)I8Bx#s"
        "xwAgx_H<{2^wQj6K{>aKmL*V+I}MADVWOCRhtx;O`Tb^2qVvgzAs#5Q3&mk4#4NTNRulKMk{$HI&t^t-?;us<kL0iecotSUuBh{I"
        "Fs-N@3vHt3@+Ui<#Ua51K4g3tykHSGq8EPPG>)-y14ZaBU+FHKg=FwDSU*+%td&_~Hl+`Yf41e`F$8n@efZ`>Tn=BG@>0azy8@#+"
        "Vq7ZUeIh6Z6;gag_L<^GD-SLm*!!5V)1_HQm7YFg>_a{de*A@<CvrKN+hLFDi-2#nD`P}eRt)FoB`b1<M>A_kQ|0)h-cR^MWI;~L"
        "9Trnf88EKVhB%c8nCih)T#Ouq%<d?yY>0@5YeYAI+;oRD`jNuu$-!=~i|#$NmVpVyM17=<J&_INc4cf(!5&ZFOhhEvT#F;vL@|_K"
        "9ky3_0r&Bcp&xh^p<#_7!CQ)z7F@M*tV~7>l`^rN+k-D-pH;rW@ZQA1CU_N^;0bbiQbR_9s<3Kx*+@6JLn@7M+Zfn~EVYoiHnsA5"
        "u>_P&in+=PX0>+}n}JS??{1BmxZnpj1U`A|32;;Hy0wdtwW|s``@p>djm3$FjCJ3LN2q}f$!c0oFL>ky7%|_))V;gmO-M*%!Vm=4"
        "mTHR(yb_v(7Vpo}$oB^zDmQb|HA@-#H;BBaJxXiHL(CT|g^IP^*od_j%Eqc&ElH4dvh$Yfmr&#Hwo(Al_!t)LEr&T|S7&~%xSTPY"
        "+VFcfVUJx=)P2PH(s-)&O@Yi{YGf?0J(iu;Aq=D#F6+}f#kw(Ld`30Hyd#a_{=z$e8uH?rHhRX=Wd{<DW-PB&E!dr>^ic3<4$kQh"
        "W^K?PJY~qPy!?&L8OAdtwW+D$21-jn2-Lyc+OJS}0&G$SoywX~C7&IPGA}}ac!yI`sZgHIm3!?#R^2`2K!JePvG|be1Hu-5?+7L2"
        "WM2wO2_Xs$$H$rJU<gD9gRsUIZzj4>t^37?H3K!!12y^*;ZMQ(gJr@X8haIQ0>fc1x{@(k%<<6~$O?<Ci#&^>HF7kE9a4*@aN;XZ"
        "p<y1=3gJ}#6i;r4q8Lhn<V!DJmV`!6tjk_K0&U6St53%whvThbjUzE@clih<?Z+7WsZqwX?Mb*^o_saY=!dhAO?8ZhRS1F1GX|RC"
        "a;qT4Qrf5hjVB+WHD;Vf<G+w~k@zec9J`~wEZ>fj4rBizIiogSuGPUG*^K-3+Fck7RK_d|<%<_qq)ooTrm);gD5g3kHbIyn$1IGj"
        "Uk6BvMM_eeEYjE(0Kw@6+G?N)p0sFA9*}z($f`6|2m62O(L6PXE2q{}g(DW}7%4h33XdO}<xFQ=+mbkB#e0_Ylq*J3dqqdsiLr8F"
        "RZ`t+msrjXv+&8zwrJaLW*j_mW_yWr3~BWc66FJzj*3u?=BfOb$$t<qn^dF^ciE+ecxpb=pc%-Ns#P+39-5>KYv9|FI4h<`Q!$kk"
        "VAHLxvCfkUp_X*;=x)N2u7>gxr!?s@JshOip355WWGG!^hx6c1f!ms@!gj+z7*P#sY*<TM?>jr1Tii%z-coeTHM3awVw<YCcs`*4"
        "qJ=PTq8Dnh3tjZ<E#JCdrlsQoad&*4N@ra@%KH2dgP(P8B1HA#_GUh#olg~ZQfu=c3cl?n&2pyq6AURS8hq9DloKo7U;Tgu=*@{W"
        "+sny+20K~zgau|w?SnwfV$1yv6hLIMW2f5l{Pc;uPCpl0gu>SSZ;zEo_6+@sxvxHxP0=DM?IT=dyCS?aLV5`F7Ja?+Pz%N|4ulOW"
        "w?{$1O0)kwJm@dpnt3L-b`lmR9&HE~y5&0;b2Rw!;<rw1)!_K|T7V(w`a`=VWid1l|4fYmlI;zn8tp{uC4<juN{7^ch-3)&&yNA!"
        "@A=NYA`Tl6K%e&iwBZ}ek^-qBOyo=Leo<YF){j?T!IPyd&k6&G5)FF<#A6qHm^VATerS9!#v#)IoSJ6>iN>%Kvxg$i<Bm7?qTw3w"
        "XQv@S#NyUfiYdRBqOA-DQaxa29CbbIwkUk`<@UrXPwjkpH<d1EoY<~==t!)bMEtPU{o4MA{Xc^t{D66?j)`BgPJo&iRX+V$WcE&D"
        "H89@XIp8Q)!d{t0LjJ7k%l$JI#*4Oj;B4m>_p(1w4^DqV(Zx7E@38KC@fAn?0-oqPof<QnxYV)d?)dv)BB=C|OdliFAMT|AQa@@p"
        "sjpe2YSnNDk&%dK`Fts%Ro@YSkhNb+R%c4Y7#Y(_?z4UjKBl5S<EBv8!JQ>GXNvPl53jP5CD{imKjQH(59_Dt)dkA+#i)A%CCkbX"
        ")uf$+9WHs4P+0-O!<UhAtrnUoL#o)&?loctmx*OCjVS-dc9r50QH-f0L`hIGB&@PTzcWbZ-sg-v*_(9tKBW;(2iX2_a$1P1GAUm4"
        "w8w^f4hEXm=ZHIODED|=UeO8es6nKhR1}CYrN@nFc%2NZnl(TKF>W!Zie#1$7E6`xc&QprbUSZPL<rF|VrZcq`$C-zOwGYRwKh7I"
        "r{n`!an$wL5?v2M8tUZ_SaRLXY487F`8ugLKhTR%F1uJ{`+(Z(@ieM_zGSK=LjSTL`8IRPcNu+S`0B(Gg5WamXn#HFNr4*j@PCB("
        "Su<`?&p3d`Yst3D@{l07ID}uNfdF29C1-)Q8lFwWLlDFq_l_@nu;WK`rKR-tVR_!dUIir%Irck|VgZGbzUme0D%0zTren63NC~JQ"
        "jkTP-s91p_KetGF5TacOZK`)MbdWN7g$|_2Y@968`y%OFm<(nE8D6F;yU@CCG|OUj037Kx?A`{c0LpQbAx`eLP(XUrPwCAl{_*-l"
        "X+DF;*vjIce9k2M%!E#s*lAl*^|k4pu2dUwv7>qTK=v_altu=^6UJUtTt<m^UcnJ=XGq6<B&{BQLPcfvKsrOPkgCUywn~kG*~wEt"
        "7V0p#L-q*JPfJQm`3unS!IE>kodRpEm7Ry`M5<SrjD@&t8AHWAQT-4S8fFf&%AzQDSbe$G<^`JIYxm-xv9z=-CSe`gK~8`UVv&xq"
        "dWN$Qc^znlJx*<!ta!%Gh=AfhO1gkZ+wcepp8#QI>ZkQP$V+^qBV^x6|3HX0f0#G3F>>hC^BTMUv|?GBNR-fnPC?8r{j)~I%nMXu"
        "`DL5@1f6vwjCzksY{}xAsAZj7ZE<5T1EDCBt*li3tUaXl3Z^1ff=t4Y*9(DIAZMHFcYnc2Y=$)DiB~&oVgsE{+hJ3DQ1XDUcF;J|"
        "T^jI>itU(uv=L_FX+Ac9U(<G3v9_AE_+}Bx*`2ZWu6~TfHqjuxv7?&YG5t)j*x1nFX#Qog<kKC*c?{lp!m9{6IYhU^f*7k1^Lnvb"
        "_e@|Zn03TUtQ~2gs)mxV4vNl<;NG<J0wA|BpR0Bn%Vko+iyne)O>cgtY<CKEN8&q`Nl337sg<5gfvyGZjIo!Ls=UdApIb?lD&roF"
        "I+B);sl3nq+o1^MoS{Fe{pm4a(H2j@-zhT+?B0B^-adbe)_*4iVZ|(YMakup^q)p8->6Y|yaLF4s4ORfCLMbn4L6#AlA4=Vss_8)"
        "s6Y0V$({9mj?2sE2^6=w&tN)H6l24mZKmrXsJ{fp4!oKX<RyV@s|>+7FP3i>WZj7*-*~nEYrKa8IIHDc{|i~sHc>vz?u5{_bojV#"
        "=pak<$$b^-zzz?0*u7uIHB7XCDR~mQ*Ql}+I>SLnWA_mrv}!d|mz+MBQv7?(C}Qoz3!shJzEZJhy#T7ySbSW%42Y6?18--=-Tp)R"
        "v?(M&l5Xm9(Q7A0-TKN6Ykw=FGa7II7(EbBY1$xXZN&Qkg^zUaqXn3W3*9S3UYf9TBNo(aBJ@@`XOZgsOl;vabl;Q#F{193g&G6g"
        "8wwOe(G|N$bW78G_|bTc%}qm)B{de7E&}cgB-}&y!xtfnNa&jblN|j>rR#y0Y591U&1jiALrw+rug0XlZ0|GUJyCZ!q?bNl`)4F*"
        "NzYA<T_n=V!sgoY-N`5j@#VJxW1C1sqK3Ld+wNF~d^FK2uasP2j1C1lx0E6E)sjiWn94O(y2Hx371Mu<xtotQuxeI1A8bhQ-vL5h"
        "Q)u-M*0-IQW{0CV7uO|Ekdji}Gzn3%mxg&$82%#_4r^pyR*?y;Bjs89?X1;<VkqLF4P?(aAx|i6M5MqDCm1myqjZW@j{QI4g)|h7"
        "z-K0#L>Fglh*F->#+zG;FDr-@yL^T;LK?e0D0y9BOUX(-(6>Oe&jK608Euq>0)<wxDk;r&r$!|?prt>VU*9?Cjv7v*cMEA{h!n1!"
        "E2cbryuU*FZ(7O3oF5Bf^|AfZc5>3tzKKySlaHN(S<6Dltl*J06hf5c+T|attRi~tDg~mEmYzr(F+o@MzZIl=sp|{$>4o*Rl(7tv"
        "heSnr$V<e~JQ9OKVJ+hh`^~Pe-PEf{Vbp2~w-esQOO!%$ZIP1ZTGCSDhZ^Q)(U9>cXes0{gd>xmR%;!Q#v0la(QK&bW#m9CvB6jg"
        "&Mop#+AgsfweDrlWWNbdl|-FZK0yW`aIr+Er}EV#&oaHN1iE}ix^ci$x-roh==~46LqF%=U;=)`n#yGed6y|(0p_VIozg=E2ICou"
        "K$xi;n=B$^uE5?L1*bdO#x-h8=gIE_;>zjAw^%gjC``JHt3Dyss~MGfmJDc@ou6*rUvJU(^9oM&@&r314sui-&K);n{KWY96&vQj"
        "EEjq>Z0*r4-b^Q}H|7bu%#;N9umM1FSW!aHoou3?HPCo9(xYPN)2owS2;>uHhe}`~CwT0|)-e*|_P<b|d8POo9+@V+ZxEP1as5Wa"
        "+)O5V#6;`$cHPn=BSa&(h#-u&3q^#+Ew1vJEIU{Jo0$#g-p%O7_Y&>f`o7AM+Rg8`4mt^LOPS_Vckab*vGq&LsSP2rP;N2f08*9s"
        "A&M?ek?PDOt4yr+bu?Nh0d4w7Vw8wZ@05o>h90uLKeAxEN=jBg^?=hj8dXE{k<O}kXG&Ida<3>^b?ha$(gqg(D{U>t#R<Hb^_L)I"
        "8?ki?Dv>;kC#}aMY%Pd}%9z3(?mY8ZU8FdmnefNi$e|arR(C@{sR-3JT?LiC<u=w(x=aYH2Bd*UVZ;bo$$u6i^1QoK1h3vbm>hMX"
        "!}4B^-pBf&LLeWkkUXZ^am)fH!Ix+4VtYms$fL^4=kkXgV{aC2&Qg)gMP+%Ne`yUvb&0|mjRJNX4G*9wsgQ-P&Bd1`94_~F&(zNO"
        "Bt{Vyxq0}rvVLb^ATws~9X4i5q-;!Yr@dkXIT-xq3+%O}wKD3%-nc$CSb?t#v5Q_69{x=Ju%>y*sF!B<F37}rd%^Odky)^W(!av{"
        "xhVm<sYy@u3g<LPX&cuhXCftGH*<&olQ0(Jv%kn!R=lf;)cYZ9O<KlfBM}#L{aGdLUpNGUwZYChIVBqHz>#5I<|COZe3(LA&?Ku@"
        "lC^}m%K1uPm633zN=_JW<BE1?t!u4vMHyzr3m!9q<2Ij5Ub{>Ou%`xp#0HPap96R^$L>`oIL)ng28tN@HRvN{UXXS&DsTsuGHLcq"
        "eJtstg=rgEY8BAsL&Q}>ti2B|G%4rP9749mF4Gp9Xe6dXh<cOY+F*A8Z5?*6T<C9xIn=@%o~N`E3{D4o;HucDB<C^ofgQs@iVeWh"
        "LgUYZscwCR)@JFLSSJPKjorFmvYr&~uWvy%CFWPlXSO%F8Q^7n-=PeM(Kv`}6(anJd4)Y3iBVEQ({PyVWBqDa)#`EU88Vmj1q4~F"
        ">@`;9og3zjBgSQsLo0IOO?WYl>8rFOQS`(|lJn>XPW{zMX2e}S`53Gal1)VZAri`r((bj{xPd4R7zgkG9HvRR4<s$8augzs^^@OG"
        "0n@QOAU#2gDy`aduN%xB#D8e+{9KHHafb&`sS9l0jPnKxNP{J3{L%BGOgjgY$gvCofMoZ>y<-o%X48lMLr+Pkie$XSkXAkNQ3}Up"
        "jDf}ZhqVp9WDuG1HhwE(Ewm~$JHw{eV;7(Z%UNB^NV+SIod<0wwH{FU-Dx8oPrw4nMs$Tbmf<a|lnllIj9E_j-x6$MBKi^b%cL&J"
        "z(z>tb{B5TlI4Kb7CN^^IFQ)`*Lx~Vf><hPQ{~i^i7Ic;b&@9b1K-^8yKEVJcEk|{?OodG7uEm~3DDbTo0ccfAZy>9HHnrK<C03F"
        "v9B<gM5v3jiy#UZf=277W~s<(Pj*PYIgH(2AS<x8sBSoL^Y#fgCP;gI#zu8FYYZc}<}+ibmm<@{=ZHcrsSJs-!l*$){`evg<q)~e"
        ";Yo*lfscN$r|T|l^_nHC;ncQ1rPzTKKz+NZwR?yScq4GLo9W{Ctmkek69q>?H!h6LbvB4VV<}u5OHbCA5X0H7M<LGm0+-%#AN#{t"
        "VFhD}itF1-n+b;jWN_5JRQ8+FiFUshXyeyC=sBcbY|w!_goj_dIlfa$wwexxd?O7+Lkv4)Q*uJ9ibFUl7bV#TV~SlodM2^4l^SR<"
        "8|BhdI_Zd>;EWM6$WVciz+E06rOSdWxzrMr=*%7wP7BEFN{^Y?%Zcw1&68~%HT|}VcrMtir3PN(u~Z93VUPjD{v&Q_I*A*BP(v)e"
        "sV>_X)bo)Z%;zF}SaSCb9C)5`@fW1Aj+bD_re3fh8(9Nw6L;_!h0`L;9T*#%MGmB`W;%c;JE1w#q-wiIRrN5DsYn~uLElHXExpe8"
        "fIZM=4s4us^emC7wC-ip)-px!`DKXA1r!{!MR@4WsLWI4^Hz_vijdu8^6`HTQlXEHi4Bsb*HZhYa@LOj5iOup4RICd0CL?%$$ca^"
        "`u>A|Gd1nXEwLWVKR#dV&l)z;XU1l*w7HB@LL(F-<}W`_mIGRM9M-huUoN`$B8`bk6`ghQ1e=%_0vRMlTXiGSsw+wlbtPU<K6HdC"
        "cMfZ_YbQ%V9CG^AQ0vHY$V8aw{bboiM!f1XM8pidqMD18+E9yM3_S|(T;rSL+Yc@9J&r9^uqP6be5GURyW_qt!ZUmBPGppZDDAot"
        "+7=FmQ3@GWiZ8BDK)-44Y^6eEb4A41iD#iyf=XSH@1fq{L=1)I&2D7ExO3W4!%kNCU(PUxlaGv>;R3sACbPI*GZitSLrbex`3sd}"
        "bs_t6#1_CT7T>HD=WQSWp7Cvnwd&~bpRa&QyvgS!aNU;?-y><Y8_b5`G9e8OocJW&eBFbSD0D-n@XYfNfT9t>0?M#Or4*jDtpkWj"
        ")xCz_87Gclbu5i%Q%ZDUZy_2kH?5g6PkW}#43n;Vuds5|aGt(w@C9vT9@DXF9<64oXmZ>El-$_8{=i^C*li79S?fagX2e~^SS5^("
        "7t`wUc%xFQv7;#}NRPUxSz{yB_6<$RBlGGmhQLf1yqVbAJtBanLcGlQ&H3!e731#r`vrsTWt`biKNfFUWps!Wlln3xqAWrIJS$>z"
        "d92)@MGkEYnpe4-wr)8Gl_s!M9rC#`YeQy&Yk!=X0DW=89DOC+y$Tj2TEAu1c%=ycF%g#Hq9XF6D<>7h<H4X{FZSSEOBvgUE6O>g"
        "oeke5YGz;8y{SO3@X%Tqe>Do#d25g*j87+`hD9Yq$k+*DZiUYaYOaE8J3lmivFkU4`x61EumbEuwuGOkMuwzo5ZIBlk3MMo=#ZCW"
        "Iz^bKF(+n7qt3CxSR^C?vP1Y2W5$g$cFwr{3(vfQrO-Bpi~U(+>{2kIcmif{<V7!`U3u`0N8=0~JDq#h#CSdpr3Tr%;hz%2W7~PB"
        "B(qe}KeKlKE!NG}E0J~vO&&urCPm6=w1c%d;Ha@7+@duWBC7fMUC*ZGEuOO@1ALdp@rUH0#ExFBXDV+iMR8h&MK{ZSCWgK9k#kC?"
        "V4%)v$L1ouSqm+w)=`;x$w6&l{iLmyGbWj^1LX88-Ec-?rxy;!%8OF?QD=&~>$abD@GZV5$O@W0qj&x_WT7~AuMk6@$_{afb*%ng"
        "khH4g_6NbzLwA3(;&4Psk(0bcXXAowB|?`JhYfof-TRKYcSpH1m5}7W3*at$VXsm(IoY#>)~|rM_~wX)F$jV?AU-I#!U^QkpJR<5"
        "dKHfgD<xImY40R_58{LTdZqX(`g(adnkZeik#v>eiNl}W!3>s~C7hYD^EHq%Tnw*%g%pa8k5&}LsW(4jLRV)ZI6gpTen`HRKxD$!"
        "v>}R`XhS#V5k6BAP&AVX_bZXnL0Dw`Ucg!SvyROR{UANO!2~EOFcVCLPHq~b8sqSH2RpF|(r#I?!55Agv)5QH-vAKpFkK$Y5PY!o"
        "u@{@`r4MRR31q+qX=U>b{RxCX6+;4|CKq2J9m{{OQExrg9v$MNc_4MjAX=+7HMdjUnd@oLIHb$o@MXYcZ7xjHFOYrcXG*<5j)i{S"
        "$?1WNtZ#)XmKep%)~~Y${UvH=jO|EN{7F5iLIbj^WcnyNWc$%TDsl*;B2*GoeJnI6F^<v3<@5z~-+t#HQ);ghsaJYT%PmJ_BXYC~"
        "2HYN+KwMJg*wKlv4iI|$S^KIjV?L)JpVYo7TCJpHMW<L<d-SM5bX4U!>Y=_+%;$=z(&dU>^xo^SgsShjDJbbq<vr!G`z5haJh2Cx"
        "+=!NqORCFfE(rp|^l+5bV0&Y1kj$G9I}Wx~=Vvl@#W9vyPOChK(AFe;#J!Ejj1?v!VMbqkkxy|2Q5muibOQq!&pfZ8v(8<}#|KD#"
        "O;j|iV)V5#Nf?#J(J_1f@}&&JbBxlxh&r+ZWx_BfUBK)8v|Z@Ty4b21o%O-9*<PnY*BDiU;ya`q^{_uowm5%bV}j0KW7gj|<mmlu"
        "ykB%=+rL66Y|^34=aZjba2C|#ZjaK8H!-v$@Xj~xts!l;rAiNENP<*Ndh0|NM=JcB&6^^;fQg&u7e|z<U9Y%3EjkspQSo7UWwip;"
        "$1eJx!R@ln`(<TbST|9G3ig+kR4qO%d5~TVoR{dhwK3XAxJvuX_Vo{P>H}d<yNSlWoWXEqkjs>Ih5g&1Su~X5GHIiBHqN--fVAld"
        "K&WY{MNn|@?Zjh)FQg`Fm_%pkBNwMSRz4729qsqRy|8^yZ4D&yQ!O{zLm0L#?A}v$bTZTrp_=BjWg+an*(f;DM>+BE<=TEzy?{%g"
        "q+*9>Tk*~v8)vMEY?`+VVZ@l=4$B+N$Z+19HDanU4f94qV71a9I1MY1Hk~HvP=zxx4=jAnuJ-a!dq$O)x0)$mZnZC4gG73xAyyn8"
        "_`ODwKV(!VdaUV~?nxVnYt?AhKAK=b+0<I`%KDw_6H;KGbfO>1dZKknJX#f*I>hoPEe4V9fqxRh49iAukSZuD0TaikO1P5)OZa$m"
        "Wff1`Mg8l9dt>QOs`O^rg2xDlz`1AbZ#bPI4fD%4sb|D@_{LtJg_BW1(xr2)LYcp5edl_c$@qzv@H?xcGxaDVjU!O;uX^rI<yl5z"
        "0pG6?`N@`56tV^tLRBaBKnf_+ViFD3z%K~VKmI;F+@!@D=Uwr}bDB9J!or1HK^bo>>^yEI8b~?Pnt4MmV)#~OFeYZOAgeRoThHxW"
        "gDJMXoC3E$A3G2Ud8+Rjh&e1iUCeq(g?nJIT3dw8!crg_#IcML(ObTt&GyqoOd?`L8!bLCO~_r`xclD0F2;4gHCRm|cG>7b-XiV("
        ")7VOmbor3@jq9U;(PCl|i!|mkh><CK7Rk&8@=i}w7@nBuJBWLa>3=|t_ta(=M@TM@m!<t;lqwHE%;B-+)b1IDT%Z~^!-`rS(FsO1"
        "g%+z;Z0z1B0~3JP97}RVbVX$mfyy<FNq)e057sLWEeq2=;My0Cpw#Z#<^W<9Khj%=a6deq9wyfGVxyXpND6OOC?Y=WYfHb*)c%$y"
        "*8PbTr15#G5a*I^<wp3<P__uWd_IHwfMDUO1~tqW9XSgD8~JlOd}zUvj;%z8JPKR05nzGM(wFku>*Y)#9V$aap-E-nZ|{_VWT`^D"
        "VN;Kb#t0Y(qkLeLHg;h>XPR;DioJS)@|8*F775HIsO9*jNxsUDT5ekp#S~>%#LTGF_D+F2F%SEWRe8eT!_-w?PQi>_Lih(GCEhrN"
        "8deoukBXH~LbgJZIAE_&PV{Td4u+^=d;FOXG=?YgS=<5C^5**K)B_*M#t9uk7P^48uGN(%;{ZF05A|7ddK@LN`G!nFf3lH)g;+6e"
        "o{kV=-S8DOCh(n^zfqfRh<8puNVUBwp*#l)AqRX)mT;9nxKy*jz~hYGC5nV*S%`W8gV`Xm4+QX1sIRArp->_jlE^H4_E;<6Ef+5!"
        "4k_FN13-~>o=n-Uc#NLNG<QQcW@|uo4T&8kxf!)P;p`hJwy=LeJ;hox>xo>E_)U?z8=oLua;>8l{NM__M;C%Xb9{N%ayw55jalv-"
        "h%?2H2)BP4^~~U#!o$T9){XmXUYM_^0!tHD_mMy$al)%MY$CJl>m7s7uE;11D~*WoQ>7sf>RCfZDHlto{30cQMUS+<euqWd=J2M&"
        "0tZX+BekFfVoP_SA}HHv`4TzNZ)}KcWq)TO8-YZJ7<QBbm3`p9WdfBuquqES5Oc=CWj38oeqNYz2-x5#9vxZ8qKbS^)Unx-kGINf"
        "R3CQV#97)HF47o<U2LKM`4g_+Oi?14d<iA@Wm}v}8qiRR485a9b)+_UZdNNZ62~rfSZTJqbtrrU=>D|d(l}<3gGq*rOn`ojbLEE}"
        "{{hD`UO<;?s&6SQx?T*K635knv6aKN)WynSWRW4-U?K&4PvelO7(@gvrsBzm>wh`3aRV+kfct*9gsFK>O9f^LyeT`oSvD0=HAXUb"
        "Y;|ChP3)+f`(R|~C)~e)P3Gp^_ybHO*XdxecAfYz{%X9m(we(^)~2fGaAe%{5kOfbx1Ti=xM)sG1a883(fb$HQFVtX?TLa!Qw*ze"
        "$!a!mRJ$`AR_Y935P8iqQPi1^<_1}>x}MwEFnyQyY_3&%*up^ARNu<2z|6W}?hF<mL>8;DNbxVKSkRojrbA_(%ZckMikPK^m3K>E"
        "NOm9Tg!*rnt@P56rhRg2KS5|hJ-RK9S{C0fR?C+y8N@d3s$9vdDcB~>wM8_S&a9VMd~`gJnV(3-J`R0|AF_8w>ah4{t)gnsQ?ND?"
        "V~x{B7&0NMrLJ1!TX)@Wh#{6v!!heZm?kt%@X}*Y!}5Jk#f&A&OVwjd$(<atnW?&4Bce&i<<cSZyDb0%hhT_DKa8KKog0ulyK#Gc"
        "jTca5oneEPrv9IrggKX10BP;oHIcYGW}%_;MyK~SHYtOs><x|i(y+B#C>%_(#U{$;mj|L;L8QV(5cwcl@GhHpC6nKotjkj_^af}2"
        "3JJ<aj%B>5f;*w^nfq{JP``1_TKqr9`OMmPDg&Us_``h}l&tgDt-^-UeI?YxHwP;QSm)SZqLzR?{b(-&GLPK6WJ#JPu!^0`l!{Tc"
        "dtpi{QJ0kEwAPL4FEmV#xWDYO4)U8{&IhEOz=~b7Bg_UL+1%B(V0tLwd5;t%p<@-#FW=9mt;<yGh0dheAFzKxDdc9>5)7?UBN&&&"
        "crZRv2gJ728`788OdKUv_jmyx8a_uktrKDaBMmF}6V%z}-U*J(dMqoLO~lthLD-vupbFz$1llKY=EL-LnLvxl*u4bQj2m_L7qs_s"
        ";+R!tjN3(PcMB#$*}M>y8Zsk;;Rg{yZo{THrO^e8PTG%(V1jQDGQwp2A8yV@G6m`pB(Hx)0bo?d9yVVQW;0gU;*Ihj+;fY3G1aRq"
        "2$=NX6e_c6g9^=M`0S$RPtYkz!=03PAJ*orZ6qe@{8BR<FeoKdu|Oy;g%c?m6zgtMYc{iZ)WQ)gT4B)66OuFik=V@P#6{t~YO&V="
        "(y5CyiDun5bU+#vP!M&D`E&&ogwr7u?1Cj51JEgZ>`@cq05jw)Q-mKRn8+t8n=<^_Tli7gC||yG6E<d;$~lf1rFyCj<Uz_0mrjG6"
        "+8{d(nsk<1zNeL;vAV^-$x!KOa9I)3$tJ_AZ|w+1AdkkuAf-&A9z|3eCO@ZpCpI8jNgpxOewLRQ;pf506fGpA|GCH(YniL51io^p"
        "_EJUp%2J*LtAorWdnHPr9!>N|XqO-OKUVWv<4`DfB|(aC9QBbbZ>D*r+*$P{pt>H?qt2U1#vD*Qe$<GeMOPaOVgX<JyO{>7u0gh&"
        "ogLD-HHxRnWvt3G_o4m+_Yv+cG77t`1ky%4?cSps1}(OJsb1Ez$SzJCRR5GJeT&2BwimyKXt1F|oU|$VL;@M&DEnoI!#@}rF{w+E"
        "DUGASFBgATEag#1urQ4#{wM6IJ|7iJYC*1Ph{^Sty!g&&m?m@bW6mN~=nEao?Sa+K$FZs`TydB>>kDQ96X~*b`=*X1JY`;3A%P+5"
        "m-pEyU#(#>%y*edps<mRWAAdHGVN#H`IkZ2%aT1E<(jtQ$?4eMaVY~_NK2E3d8C(=?_uKaq>UPXXX0FzF%!S_@1&2?J*a%;%8cut"
        "Jag8ium}8loDCs8JEj+1(WROas1oMa*YS`QK&MkC*!P-L6-m#~anYm5lysLd_5H!YrlY302%6^8DD05RZ4wDC5T&iVlW%tkONto{"
        ">!Q4_C_!w*V&={!Gh{GSEjzew%~C6uzi(#(7wz&6t}TCtHc~>&W8z1wAQtHfz=1k<b5Ya$hpN`WbjyN`Tu?L^6fwyk{=gvjOL6!I"
        "J7g>^k%7vSx{52FXfvI7sD>1KN%@IQtru4c+=xP)*!_}VT<Q6c3H1Wyo=v{lv9Yh*-<g7=aPygbwUEgO&PTf9)+|oUGb9Pb+#9ro"
        "k5h*H!HhpAVj>ftd?kAJV-`|RMDb}K?4*n;WbmVALPIorCe(1<2N4dQP2>M9Sh9NanE-H+%4`}JUnVhVg{he)>R@h%GeSl529ws<"
        "(4IIv>5Fe5vJ;YI{nvDuFnsu5#72l8U8plHBC4e``BUEn1>v#f)HU>MHnJY3hfL7KED>1TcMAqCQvLzqSH&~ka4R=2v!O!-0uiJ|"
        "Hv%g0OlzEonvLJ|bp8U-dy;dV8V53aT4yEzVTRH2eYKg^c-|oBm-_1!4x{@bHFfNPl8^MDk0mVHWIzBszt+oHw+ar48&m8AGI4&H"
        ");}zCS7M``(d2?94jB=Z8MK#{kw2IE(otuw?)OU=_%=kH&J}t%R#HW6;zW<4{eV+QaI)i$?d!#}MUhb1r}khJMwH%UY|D6QRrkE>"
        "Y<AT03s7YOf%DYMlhq*HlGX08DQqTbiL+J4!Og8+&Vnp4n<GpYCaD}d^hY1{W8Iq){@L$?h*GVMo5Nhv!xf0g6n-X(l$1Slmo0F5"
        ")!}Qj7)77gj2nJR16nSeMz2$e^$EOk5)~Uui{p+7gZNA6V;LNB<6od9>*TML+SjoCdfm&}OwTSkvN6M*5ut(f&DDVoo_%Yx(nT!B"
        "vq1zdwAF+ijfm-CB8UvgrWmZ8D|&4U!idAJx_NBIwX0sxT6&!c74~rsZg7AnJuSN>Hr!a}#grkVOhV5zasw3$e5$N$O%$PA_tJB2"
        "DSB4$hw?P{XV|+PLD0!Ou*yU(PAs)DBwfxB{CL1Ii|>3Kdsy<>Kv*Pl?R(hQJri{<=_vV$g!@ilcuv3LlWhW}vMlWsz(?!s`1Kux"
        "O;S1=e01WkA=+@}6I7V|hrGN7RM*{(rA|#SpncXN<3;l=wU$IHS-Z1|^PgaeCyO!{NpqlLs1cU+Wm-F&beI&wT*AFA^S6FtNlM#R"
        "7>CGtc!zG|Vb8A0*)&MaXHBAeb%x;+ZEiZ4B#s<(q0-3&g5!3lkO5qjpBP&^+;7=Yej-_Mux~eZZzdIfou(&V&4eMEmX3rb<M-Od"
        "+J{qI&WIlWaQ{Lk&muG+PkBuL4OzjASxUGb^f0wcU|Kx3LoO3AC`@x(#tZoR?JQYET1<Gk5E+Z<Y-h((W>QizW})YG%!m35*3EYk"
        "N^2gU)KY#O==mulqr*WsgQ=-xkPkJg&6>U75BG*_Dm!S0iU8A+oz|sM!Cb53!j<#$9poim(Dy#2mtyk7@t9YxqB^JCQ#5^Vo8sIg"
        ";So5qS{p{u;Z5iPuNt{*dt_^k{buS7u_r!=ku|=e)5XXXP1*Y?;o(fPo@5rMaDUG@7-P8dL;J)@<!--*05J9{B!Z14U^Wio67~dt"
        "qw>fGHr!Z#z67mtL6@rE3nXX-xs0uB24!?m-tFFHiGb*NJz_Ny8EiVeg&)4vSWS=n7a6P{{T)^;2oCNSbP{$Y>a0^x-K?Q@*d0i-"
        "$#}NSDD7Mive1_QYkrWC%T>l3VY+2vEkQ4!I`;M*odi|;o3i&uR?E$-(L!bo`hwvzRdv3IKznl$ag{<tk5kjworsN?dx_ArK}Uwd"
        "8Ds3CO74g0Ec}>AR!n4v66gkx5gmGSiKd3%xlF=aES-d@57^?r8CJu_n~SgI7HQ{MS}dMyfU2msv#C<QIMm;PhP5%?(GK1AFUF&3"
        "3=`U$I@1j*Nj_Yy=ZV4@9Uv5i-K^l^BGd1bJ{dJAjk*{klt5fRdPW1bU6hs^rKoFgIl9>@P?HExx&logk6ONkddP_4w-qqW+uzcA"
        "i9MdDWwOLMtEuh$@4(bm=2P7%R7v@7>b}NcTP#4}kDs(RAGkv@-JZ$xR7N}x=B}8RD2`QtJ3KaYxa;tO<A>e*crZ>}PnBbbkh)BX"
        ";?$H)m0Br2*yQvp>0OqbMO_LN?Oq$haG?#57@C}FI$CH*d6rE}9sh`vbDjS)!?;MZ3CYA|rDCLq-qmJGY6>du#zOceGc}6Av#M(c"
        "34wCj?b&oO@hCI)vwDabUrZ?d2b+>rkQqA@FTgjpHq*fCC`*SvT*bUuM7PUi(#V|E5tLotWdk*G*AbVf5mq>)O8p?_JsjsJ8w1du"
        "FcLb;3KNuU>;$?yM*5m+<v4tbyIV~8MM(^hM~)I9rj2A{`9@D%2hYNgi8oC7Ww||Kj_&j_(!n1oVd+f2V=Cqf=T>M*mpFjpWP`PI"
        "aoCL1Uhgx|T))g_0x&V2Yf*#v(=<$YqB>17i_7M}Uk3~tMcUd*WX$Q1xTz4*bU30QyspWHC8FDuluz^1Il+W7nQ2$Er+=8Td@ZBa"
        "o+VX;7ceHP79WvW%@a#h!jTx`{H*;-LI&R3r2?}fF_in80R86DE_w+DM2`ao-6v9m_%{B|2S7T=!w)>`fvY3k_AnOySa4l5qhVEF"
        "W0opr$Wt|?SpUq%Rz_c-^d1lYf+O3o6ww_0kGon=CwPKhZ&HvL%vx4aH=i~bF#K%;3K_%6D!kwdbs62OJm#I1z+*kqX&fI}Y)Pa|"
        "X*tUHYBTN%PD;-20vYWMa5}5<*zFae{!#cSVT#BaF#SffXqm*wan|KJhF+fh&F?qfOb<V7v4|!<=(>%Z#x!;d7QdZT95`zK4#j3R"
        "Pu$iSEwdw?8g%BCJsXedM)i!s*K{*Uq@M(Ji`F;VJ~~RIiG;g9-J8Gk|6DN4%R(|;Y%+sl2#msGY|^3MQ<cZ{FYa=lFI4k+dM8%!"
        "@1dUcBNZ9p35^J#pq^{!P09{V-LFoJyVCDssJ@IWkd|>Y$*5QgW|K>&!&6`EJkwD=)Zz&{o$#yj{R-p)7cb#KiyFhB9YUOhjaxf*"
        "yJ)V=0|GJ2I4j)-%LCGj%{#nFeUdN%Mxt#(!@P%`U;&9z-o~iL(a!=6G$(DK$~>_VQ~i|7(87+nT>$o^^5M&eZhb#PU|<|o4*Z=V"
        "jIeJ<S)VJHKQJsZ+5{z{O~HfV;!_rCl>k52O$5Bo<HgIu=a(Vq_30mklN+HmK8!Uk-Pk6VAJ^{;J`-PT=w0t2i0RrrB<!MHWC_et"
        "AQNs-zQDWE<{214+0XcV{?B||p-Wr$+u+d425ach3G;Ud!*9iTO{7gH6vx=ZJflMsaQod6yiBP>>(^ji+BC-DVB-Xc2m#}*tSA_M"
        "9beIE*5-Y8+3XJ4vQVY!wC;6<<rr)Z`|`t68Y4wlWTa^?{?*I*fDNLzJ{m4xz5;Pd49)ay7EJQm&~aq2CHYo2w^isdBK|EtK~=Cg"
        "g$DN1?zpG_M8!5~Z^Q_WWU;GZgwOA{Xx4!~Fu{(A@B-dbCInJ^zs!duWOG%)60qAnx5q}M_{%pq24H=1L)(RViO;voD^k0Kd*Cn="
        "-8mg*1@n<}s(3`g=6NgE;)yj7MZXrTmD+ojXvIWLea-T@)p0iI2nIk7k)4~k8hhJIG6RWE%hA1K7P?SH&FN?KPp4#5Cjx;?CJhbB"
        "$Wv8M8FYxH`JU?|*3qkDA2QLDWlgVzt043DBc2#t<#PEhepo4{+A_IX{teUChcovIMc86_LBnv0PVTj4HUvg1n5stb--Tsur3#`l"
        "o{{<yWA&?sR$>0b{o4p^M#$wEGSKfz<=aMVP$wFaIC|qr4|?SnnP@>WWEy1f(iEviL;6p=reuY~^Q;c6<kJKVm<{WcvXj+hSBF)t"
        "QX(2mc9qdBnYxP5`2`b`-&3Vk>EUgetlIGyJDqsNK*oC|v~bWovh0FWN=9mT0`=|s%YDTcQ!FqU0q8DXY!;;nTG1dg`(#mi?%0>J"
        "3<QAOq}JZ5EC&=lV&f-mN8A5h&-=u`kO;hF7lbs%47n6fvtis2lc!yg#$m>ab#;JzBvX6aC0Max;g>DzzG)m3LDuumvKefz&D^_$"
        "v!mPv2=AfUP{Gqa{Mu}=nNA2m1vXn-jwLhuw&+0&u5Q==JQc<Iez=$ZgH57&C-pPoSE?*BK9A@;JBF0RF7%(;m&ON@=ff%O-S&W~"
        ";+xKfAgs!rIvYwTu4c1Y!=F9v%enZ6|M?|U9*&Q0Lgq+slJ=F`*`)Dh&-mmQ#)5ZkGK_(oQ|_OE(j=wWc|96po|G=8ecdkZCd47J"
        "esZiFQA26J0@d!TFNa%b>#SD-nbtXhn2;s`LF<nP+cI)m9|v%46@uAK=%g>&?u&5^qxd$fu%nXa2pwTTEVlw5`IeG*WpkuM^W;EW"
        "HH2ST6C5!x8zQbAi(A}#)69~gRSE)fTdDo@Y}z_eRi6xsYI+o1nJnyn15@3@D2-f1b@QsDGV{a2Z-o}7ER3$;M8q!n)1nI$&xsh@"
        "F~?@dyhw?{8EN>GHKzaea4!+EXDXYFlO&TS7QHXCF8UbNNVKb2qk_p|MaOg#p@zkMd%%j#js#hRt80{&hw!sY(Uob72`6_ZKlQb6"
        "6x@&W)M4PL`Q<ASxKf=fYTIb0WFr@I!NNBN!P(KpA-^Nd6bn1rv-aRPkKG*_*4}j?dt#z?d{m&?(A3Ti<jzLP13uVdeC=|#KMU-w"
        "5ZVOw$s?sEtzZ0^Yn9CNk8`cPg!TG{ORT7M%ehF7R9XpT^&bX%SFxyOc-vpb()pNp=7yjIh<eAPZdWjI<j`Fu2%Lwg^I>=5tZ6*{"
        "Z;iL3#lcJ#H$o-PY3ysls9S3pdjxbfw=EoU6}NjT6(MvjmE)#Db*<FTd@yAT53i(hVjr1)rF1jV9mf0xVx+Nhch%XtDGCj#Gk2Zw"
        "WF{JMMy>||;L)+&Rt1%}T71_cwyiG@-<2|#v3MX;$qF%*UzSd%uz5L>Z-N|M7d~RQV7-^(tPIZAk2f;?_!Gc0Bhi&wu_?)4P=VQT"
        "C(3CD1joFq{(n_hx}K=EL?2CN1u-%Th_(zGB_yqghS=o1`vvx{s(pW+?>lW2_E5EI4RXZA45P~qgzqvKh-?3+i(fM*z8JTtiN5z("
        "r48+6OyE4nAjgyZT?;LgTYA~Wi=ai=N^SBa8RU6V(hP^{wQaPeMJ{hg3mTiTSZITaUe>2~=D66({61S)iw#YeKoBOwsBF2sq+1mw"
        "fD-baMlM^<Nvq?d@)<pf0pPkB#MsMZN!ozzgU1IU9K}(zUf^vgV2aV6PL+)flvXzOg=(>i><?o<RUr5BY`cjUBanNF^dCZKa~Wqj"
        "wy|FHxG@xE<I?gEb-HQQ1cvHkg`yc98bU~$-2tab`HRKSFhIpozo2_J!cuLC;t#mk=)Ea_1Uh;^B<V&c4LiH4r**LMQ||aN{GPqe"
        "e-AT+2*Xlv?e>Mx$oK;sfc#i(c|grct-mzOTp>D{S3!W^O*MFcoib&j#UWM>UIJ!GxgE7E1^~jI!2@r+B!W8;r)J#~9r<^&-v1H3"
        "DpOI^V!<Lej_3K0kS63HJMdOCnt&^x;}b$u`Ti{@^tj%w!B8dT^DG`e(j!KE_SE`)Nw?+$0yakV4Rfq!|J%9`QNym~cOxeO_<y?t"
        "y{xy*fo$2szd58+cxnR(?Qp$2%&(I<9?D7hLH^_#Gxr{$miTm2UX&-^`U!!*eTuW{nwtypC%Ps{@N4#^aBgevuGEk_PK~S<FJeir"
        "Be>{h(MzD?)p13mi$w3C&#KnF#g(bI>*^FZ=$7f;s$D4rD<}!IvB<9)8J{LEN``{TJDv@PEY`0_6v3aeRooE974Ymr^?tCm)%4sD"
        "Cr52x0V2eyKUGTkiz;HpYLPXe1-g*I#~1mugS9mfUB@_xJv30$EYu?l6g4_MDSp0HDnYRm`dCxU-UIGLm{$*p+ZRk#^l*|tX-JcD"
        "E%xx{ESKfwaNqFf?nI5+92k-;`{tdB(;iKkTuW+Wq$r<2KQ|dc-(v3XKZ(ym<^?aEwDWQPs|iwfZ=$N>L+n8~VyG#T7BQE%2rHrC"
        "HmhLxIIdnNY@nkwv-W;LDzsDWaxiyzNTCIL!5o&0f%bZZ*C{|_oF}t>^(l;1rj%fIL?5pv*;ouM_7m|PD>73`_-q29U}6Tq%uIgx"
        "Xu*#d@--*(jnqZk)$0YIBkAyJvjl}b*AJfej`xo*YX5O>TN@^WWGh6`OkyGG`KrMh_RuHz-ELXy0MeL0r9|oJ{)zfjP!4MqE*Gi)"
        "S&4~@B|7rEt%mB{o%BT5e&|n=Ev8^tWebK;w<ta`z<Bzj+TS&2cnz1{Zg|!`K>darhdLeW`<+iXY!cpygC6yCy6E!14ilpCPD4MT"
        "H+jV)#MR*g=DlAC!t6Ll|53RMguz>_r4%vM`@NuN+Tf_!4l@+NC+24EwIYEI-h%rf^FT2uN@9Wd5%m-ScJ%N9+v>jF(CLyL!B^_i"
        "@Dh}ZUK2xT5t{S{e`k0r_MHxgz<QA>I!kWi2HHJ0&{ihFv_Y&e$=hE9#`LnGYj?MC(Pd}Wg?B`@rG1hUgViruau9xyzh%AtMRmvU"
        "8dF52&Tn!N2Lu$Fe<OGx!+PV1veVyLaepLz-PxF+GTvEI#Es!cz^jP1u@FSCAR`UE^lH4?P7wg$Hz!ehpmG-K(A<4oG0=ruCNgXK"
        "*|(hwDKdsnJjm1!Y1)S-1;Ya=au9_nk?ph)5;sl+k{t%DkHLQy=_peGz=zvRaqkTcMpt{vyw`QeEgxxr`rj*t^knd@C#yW3BRy`j"
        "#nAuMf~Cv+0Uw=Z<>rDPz3$T`$lqd>`R1|OQcAXD^J^>@p}?!5;PX|<NbJ*Swx2!SRy0QB#L%W}7Yrp}Y=*qpX<~3D9yNM#@jKGX"
        "06a7N>|+tJfxo5=zei48AMq-$^^o{sy<Gv)an_(bVPxN|0kUtti1O|mrf}_loC(894@l^MFa~rZsSm$4nl2or<c}#JjZ2S4rZFEi"
        "kFs0c4_`t+0IC#*lN>A@)X5(SiqpGn%jqVD`1wE%Aq68_R$dK$of9ghqF2io&xPZAp_%hyE=#i8OIr~DapuhVQ6aXjmo&O4axXz<"
        "ob+-NBz{O65@*<I{22+Ebt@uyYI)s&wZf^0jg*S*Y?l*gehf&~x#)Q22?wTe2<?AfwGPh2FZsjzKVclo94f!FTPy$%FnAk@$axbK"
        "#9V9z7S-$#m}qBGSUhe`KA!7Yhj!fKbPQ})$I;R&N#JF@$*GT|uA%%&DQ{Q(5)j%VkKu`ydmVr^J-__Sdi13p%_<bQ7bbF_2g$;V"
        "rZX03^r-2eMJU$Wq0r=4sHg6Sj=v-7u*M6fp+JxF6nFtc2PReV2fAU&+dpeCps&kBxlxeer}iUgzNf9p=|mw_0hYRbi)fKAH!)gp"
        "VWm2Pi-7}vx7W1wmI8_0@aIoaZQP)>srodZcqXc$g%INPaoK_n+4s2V_N3Suwi%y}v3y#9K!zqoU_c~q!#1-}#W>@7nUNS8`>hhg"
        "A#}{rRfgB0TyvlL@d%K9;vYO5IGV>Rltb|nijvrY<H-tI>q$`9iAS#wmuo#sJ%D)ClxMT@XU(WV+_9~Q3i2fT+5xA2Xsz~JbUak<"
        "U04f48Xnom<6$aJ%Aaeev(Fxgbcy2kHOGWT=9SxP0u?}Vo~TDxj+lTqF^mh;#unznqCdJmz0kYq-8D{du~_Tpe^>bEG0_h^h!#oK"
        "D;078vrDXtB5Q+^P1<+DDWtONIX`~AQX9L6@B*)B6!Z>^s)pf6+#AThAlt<6bPLY6;n;W+c|xlT5ktEu70&CW5C`rXPa(n;9mUs{"
        "RrB8?H`meA0==l-wB;h8EUf)zNu_T1d7@We0dZHldb4)(3nyRW@NdoHyrRE8)?&ze8r3RNjDv#%nDMY`qulc;sd7lo$JtUi13a_U"
        "YSAI;u5r|TicTv}?<LrjdQJ!NrQho=>!9HnulH7iPH*T(lPO`1RRO~`OUcFG<u3lCL9^Q0Px58kGH`@@je7z`Yz0P6AL>eTSzE4J"
        "v$*xH1Wd1_9ZLlTo_9>#$qVOBjv;X?U;O~ylcAM%L4oA1A?Rh=`HQ-Oo=47&Ttn_~#=vZUhZu2Eovw&^JIS!uZU}SBNqB*GYJtZ9"
        "llOXiX#dNNUfKyMgBV?fNu|nUnpIB-?Zxe4ZpKsOM#coJ5C>s{k~8TtZeTju+0Xu=>S8RMH$o13iFUP)xs4JZFR+sb-s$6iTtj5N"
        "22!|1j#*<Zl^?<D)j1($2jj_x+gaO3>Roih@&uQV1XaMH^9p!dK8ikEtAxIOrI;4}or{wq_*>TM&Vqse)d+kOZ<(XD)KF<_=UbMv"
        "H@<}?e_@`{!5GeXlyw@0sw4HWS%1HgPvh)szoh%8q+@XTWpZ06^*+?(OY<anJNhW+vrF(X8>?G0QMX8J%M+jIpR?C4hM9PvtT)IC"
        "b391=9m{aJ*&&8+CN0l*W(m`r(mSyOZ=BVyzOO?mG9LK0|IA_VHb(6JORw1R4}EYX_|UE%gkQ74&h!(yEaBFs(nz-Asu+fX*6}Bf"
        "+x?X6cf;Y|2+PF=8RX<X4gAq;XcZB2I3yQN739}pW%>~LlSmbptq;GnGMPi*G;TlUcZz-*x&n63O$vX>e_@)p+kOfhP1)X^sgzpR"
        "fZ1hA(``^;nauk5f!byHc)wB%fVI5>=3pouFrp4g_UWP~f9TN{e@(Kv`iy~fRQgrNiImc<?4^{)mkwuQk=Gju%W%Uv_7v<>X_aUi"
        "e5Y!C2M0=?ujJ0Y(1bmNT;I_U!Vf<%j9WTF1WR)bmMO@|M@pjkXCcHhd*D9M`9U&A((36CJC&!+6dk%J%?^XB+0u<3zf)wEA)`_1"
        "+@5t^Pl~FDQ=LZ1Pv{s5(bs|m)@W%C-R=`@vYj3=uFh7QU4sncEb;^vV*HMooPH2-;_ldvamy-3{1|GA2CFprVRV#%R6X!zosLxu"
        "1HSp2wnA5pG5$(Vp%n>>nD@@?K2<`39nsY(zb1#*)U1x)&&xzRTQ5<-N_JZMVigG;nAzjc)_v;(rPOkKKU0CxuF1L2kW7rkxJyF0"
        "KlDFwN$C_3RD&Z^)?f8Pc-y}<sf{^gFoiWqDM)0dn1(4gc4iD$XtL-y-D_I@k0d98N$vFHbBcyHqhVCPtY})H2b5oOI@<{`{kZAR"
        "c*YlDi~dzt?_^pU1=u~8|DZltru||CyJVv^aZZi2XI<$$2>Tj^O79CLMDJQP1;dWXxY7f<%1`4(GCJ9egLn&fiPt(6Y2_ik_v9UH"
        "HFbqgGmVr?Y3JsPP$^&UQMNw&c}9fy1}Wx5Laqq+i1Jxo1*Y4dSR;8u$s+oOe-ajbR><>8IzK{W&m8tplMj7KnQ-y*IFZh(9e64Y"
        "_rhyIAtQOn-`qs%Is@)9+}rvx1|yBLUY;Q|Wu%03a!(wL`g=)!8}$vsDT@!ebsJg-iAz%5ciEwQ=h;sf0+gIznY|vP6NN40QRd}d"
        "MJCJyiH1ZSencF$*AH#twm_4+xn^C_I2V0E$AjzQT?zCnoO+V)@CRZU5nLY|Lsu$X*CiLM4b^(x%zM)l0+9?d?AUh`#0#QVFvL^V"
        "iPU>PqzLI(XVFaozG$&mQw77Tt(<}L(*p_B^XDCzWX~7o%N*W^>pjMGkZpPCG45c^=J(t<mQ;>TLs=Kg4T6iB)9p}j^P0VIa4>4+"
        "d1*MIt;>KWHrkpG(T4Lag&Z|zJmKF#tkpGHg`YO`+h5<hFdh4(9XuRQ0Z|){DTZlPW@V5XLS{i<5b5mkh_*xfQXdPjsFAC6{}&s9"
        "q`av;ro+m$7GOC!tOJy-ue9|IYq7#IG4t`_?5}TE%xhDhlpe1YW{hsLf!YM1KlRNo*KLWtnaW#ISc1prNG`ueOq@Qn%Tb!Yv_!}&"
        "NYPv<FxJ5b>8fw~iv*vmKRC5Yea>hv)XBom2T9|_KBdY@#9dNxVx!>-QG>T!sFhVzI-QCoPr#e%s#nyKLlf+hu{$hl$b4+BhQ-bh"
        "1}5;OJQ*4v^Dc0arK1-{i*@4RpA9tnsN-vA`snuXyX<Jd$IolFHNUvE+&Ir#LA^5(p81hB_L|4lQn`@mwO#aBMz{}y6w0avzPb~t"
        "i@7h+$Ls~#*kZoOUTncKllL^{XoRPx{?WLS*Tmi+5f#)`K!<=l78mp~!y0w2+Tq7CiMM|Kq1>16wNeXFaFmX8lsd>-D&`;D{*Z5s"
        "orMBCzrEPlm&C_dSs_(JEe-NAP$E7|Ro~XhP=z8=V!y3Hz&h)K+3zk9r8p<SPK&65#0?+1(37@!CzczMBDDztw3oQE%Iy*<*Pezw"
        "`p`g~U$zDa#)p)ykR%;Lu-x!(MrXK5N)0n{-$Qo#vez-a%9c~`rn?_Jr=IpHQ?t75J1(TWI6pf9d*Uk7;Tsrod+fwl;=#_kWz3mp"
        "I=s`Nrg+l8pD`2Iu9rjOM_`TbV(gI1)Iu|nv(v?R?HaDV$%QlVvBYGpWBGQ*99(&?<9PaLA_X?jA$*th7<Re%K-;?+sQ#uQXR##f"
        "rC}3OTdt`qT*_d=!opqMOK=qe<6}}2Y0lzF4z=%INgk59hGZVU1z{;8LA5Py+UMd##ZMZBV)st@n(A?hgjz#iKQXSuR@=`Pe8BMP"
        "9|GBGUZIj^0qy0mgS()7X(t#YYIn5K&Cbr_j9~WJ({lEL$M)qkt9Lc&=PoG;7Y$vfIl5fMf`8%-gjd=1l=YAvqWE8j|9~@><)OCp"
        "F4(?Ezwr;ba*{jI<P+>;DJ8|*fCARph=en|;yb_E4)tg+;gQtiti7m7@sw5oB&|f0b)t+o_DaVhK1Iqs7e@z%VU<0whAk>DC$^(&"
        "^6`K??1leu<TFJWA<x^)`^`ll!~Kh>{K`L36S>N_E;cDz{<L$Nz5nQ#L0%>;XU`0;vAlKjAByq~b$WAJ9i?Q?5*01UI@=Jn%Ws7T"
        "E{TVxQFlfyS{drZq1~G)B{w~h=$h^2t#`$aGWRxTIK}p}|4dZGYuWKaC;>EgQ_QgZ0q#WCKKefJw=h~Od_`eNSr@;tOW_h2`aQe_"
        "hhsIP+@;F8#6^Egx2KfgTekOfa1aiHZb3orawGQwjWIf5mZ@CoP^HyRHRY6@2_N0QxuQJ_d8`$=f+7RYGl`}1E`>{Btl}z&4HoX*"
        "fcG={CwdnQ?UI@pZNEo5)Plk#8p>z#{ELC*SNT2XP0Bb2T=!`5e$eyIy%C)L8=8Ws#q2RPFAI5chCIK%=D(O4F{RKV{ua+)UVuMN"
        "PPsMX*yL-jE%2VMNFg8Y`ed7c(fvQ=q+kYYaca=6X==JGV5nH@-n1wsn4f$T+M2PfW-g{XM?}9-zwDgcV!pJRjJ9O%t2=h@MWqn?"
        "Oy<Zb_ZI%9AcDLJ@%NmYj^bs@i23hK0K~_vPiSacT7M2;Ycr;L+~{!Vj(b7qw?Z_$%~A^ty|S%*_XvlTDn?!&H-@1s9E=t^Zd3(x"
        ")NWZqd}TLJLZbbledwr(ocAjdNajqR#ht#(IqrqUGm?e6YGEbhTw$6iL1B9@C*m&V|BUwnlP9u8;iNq5nZ*%pDq7?S_GCkY+bRjs"
        "Z(73N0_WkJgp5SLL!JXBw2$Dgdj7!4YOMQB#c4~?&@O8<5DQ!GEHa#<=j{BBCKAm8rJ&CGU3YY{+gzZ%QFA?!(aESbo<ERgI$TEc"
        "p4ucP9GTb*X8C+OBS&U<2LGl%YL9gl8!2#8XVWD^yx~;FE%PHC7c{8Sq6n$BqlKNt?OmNpsy(8EYfEbbQ~67N^Ui3LD!&5M_PuF#"
        "f@3ewtv9adGKwA@-n%?a`=HCATeDvG3&HMLr)z4gHd^ve^er-j)7;Awg%-ni!;$IHO(8OC%n_)#(rLJ}cG3^`3z$-ZL!>d9D^whe"
        "vk$r3q+$vai0NAQqw^BV>00Uu^rx4@lLdkDC=s_6T%GK*-~<)A#6IJmN>f`Qhu>6AdRKn2sAC-;V5leB%(E>ct(b<8ftbOTYFMSl"
        "vGH(@h6$-Z=PadUl%YiFBK6Kf7Reu#R)`s6$>#a3f-|F=+4vm=V{QKj0q6_~"
    ),
    (
        "c-mEc+m@nA)9w9!DbC1IISPm_1w^DM8xd{F#j5YwH;@^T{$uow0}CND4l`!V$oBmIXL2W5I1YxAiSOkD?`+QeuuG>8qRe$cpQmaz"
        "eGo(;tG3ck>81~yB1>t=-}dB+qPOK~(31HElE<}s$q?tS2?F00PpP;1`3kR`Dpe}Xak(N-A7npykSEAmL$KHS^daZZTH9rvSS(K<"
        "94j*&wR-*=MdSvH>wd`J@TVxz?d@^7!e`gO>EnW4Y1L8}bNJEh*w_twg+|`f5AItU<&nH;+edZhc+1~Nk5wwA${iO(48@-OO&3{m"
        "6us!<^oHGTqxq>t{uuSgy|jbhIUCWkqVt;;dfyube62fcu0fvqRJ^$V0v(>(D{6S^EK~V=^&(gDmCD@?CV9|%8~Um2;T0j=W^hFf"
        "{pHHCZXx#$pRiPBQ(G<mjd=1$+>&!)pO&ZQ9#XUVwP4|gGD{SXzK?#+Tlo!l+e_v0pyYRCMg4}qQA<~$&vx>oCJ|L!H^uQg^5K|N"
        "_aP=LDivvP*~lqbDn43EjkTxG7Fm;(CB(!|etB`^lA23pN&QgMMXa`b=>CwMJ4My?y?T=yxRu2h_3}G{D)eREYCZiMGuiwNTk<&f"
        "Haq?XizzEA-)`mBq1KyM`RS#1^w|daHT{D(P3UG3vs5?vo9=>R%Rw}-o%=pS^n(;i>b4;7lOMy=7}Vs7x3c73AL!}~`LqTJwS&nq"
        "dYRgr(1y-#@vQlZY0I(>8(gVknJlj$8T_X7TCnT8pG^DH)75Fc+)u8sZg#GFSMsBejm7Wx3f%21gye5#*Yuo5HkJ>QxfsIe_IPW)"
        "zc<u&+T2Y;mwdRpiBtt6+2A_z_%=mTo_5Z-!cu96XuAP(3D<&1)<DcR2KNj)@}tLI^?ZfJD(PwrWPgMx&ECPA{AlNTva!UF>E-UN"
        "{%1w@XR_W_J^S$$toMEz+!P~)lqLymy)C6ij>{_qYKI>DYDs|POQ{Ks%C(qX2XYNwf8kU82SW}2a!dN!8<nrV5_nTjIavvO&EnoM"
        "TCa7<sPW19QJvxr1iNa@{lpQqgT)d{@cIW|$`DX0L+{)N`EVR!A$j-^-;}>c&BLAJenXSoZL$Myh{;n+=WwUAatx6#P&9Rbb$d)f"
        "$R}UBtStVny~r+PRiOA65>TesJaf%1Ay>rBjXxMaBrgclo8D{%Lg!7|8a)JJRd)Aimg+?oYYYzSO(3&H^lt;bL6q{*?!P%1NvaS9"
        "58|4{db!bR=(Am4qAC7>*Qb2AqgT4t6J_s-tMhQ98s7BmMS71;%MZ?owxbU+eS(u|S-vNe2c7&!h@JznonvR4jaA`VOXJH%N1xWf"
        "rLUbC{$tldUU>0|lfuhc^5*N8hMMH=48#E?ch%NHRTAr!opy>YhK?^Mdfou>+T*joIo?f5|Jd+5Pg#+BbS5!#X(~7lavsHG=VUJ0"
        "%c*go$+bQR2fc*-S&Iq@8-gs(TeAL_-0f6FaqYF3(Yf+ZMPB<D{Rmev1?vqqza)~+ZWc@5ste0ouWqX^cm-qIE_N_EMt*$pjq}5T"
        "UFMVIs`9CQE}S!cHqB7ZOFAS0MXt3D-&7U!k-pF1<+^A<G8&x3yW*|YqfQ+C!lnANGDLXofKPTYL`y?z&o6qn`<olJGc}5$l=iAl"
        "jN;yICm7*D4C(T23EpHE_|#{+J^9a#W|?-&y`B)Shl`M!DYNV0`U8p5QbGt%M$}}(xo7#uvLbRtZ^P+p1H8g#sA;>v^zPsbhGH5a"
        "`PvkBgwFcG)MgU+H9z(6=H4#m1w*XG4#HrdHQ=Yt=EaTjH$>%*|FSv&3*w<yLb@PVH5>exKF*X&EN_qY#{KFg7)7i%&VVuT^t5X7"
        ")W_;c<IeKh`k}H~2C^zW1>{iku}5#f4SqH}-)PF*-=u`U`4&`1WsV-I6(&mI>dgxx@~0#kg%^bpQ|MH(<kf<~%1-jXBix`YY>VR2"
        "Tu`Ont|8RCgmSquZ{ubyy{sq0V&;Oy7O#Jbk(>hBXxmYS;2jlT`to5xke>fgKVsGBGz=#;vIka`yS@5=T~Ncj(lO-i-WXgF6{W`1"
        "ruxzg{HKW1)q`$Up?tU605RT>UnIs8qeuu~njwxM6N~4jJv9%qzI=^h<x!#gb8Jedw*k6G)+tO1Qe#Zn%x}IZj3`Y{JZ@9AqUqYC"
        "dpfz<%X-mWC|<I+zzD#wBy`Tpdlg<vj}9p6xV)9}yqh&t5^LcF#^<f%Y*_HyvhdbL&_XbzfKPV^KpTb-dm+Tps859lM84rT+BD@n"
        "j_17N-;nqlH}N_IW~au(47e5upj|e2!h8!xT5RVag__4uT5YAD2<5@Hv5H0trB*7RxGz|Pz0}JeK}aQ4!4zRP2HzV$5Z|t+UIV91"
        "&J#dyz%^5M)Jkyl3*YDsxTby|jgm$G(MoWCg#HP!H`|Jyh|6mUMOkAI5}r{9Z|auWy1?a?u5k!HXKnVLf?mIib{lw8`Rs@_f-F@q"
        "QgF?$Y3n;IU$`-9DBg(-A^BCnuKWBhBi`9@w}b-PhhPi!0%(_Yd&uo-1SFK6VgQ<5yXXFkm%B;MsYsPf!@!knM)3~LRCTFvVJO<#"
        "LJb&A2$I}dGPu~^N9zp~LsxF3#n7}RwXCnN@N#Q@m*}urhS$U<!>~`KgFqaLb^z$Ml8^nZBCoLCT*OF?SUh;q5Wqd#j*mhpY}#%^"
        "g3z)CKZ5GDbaf`%DdQ5#|Fc+Yu<)*T>i(<HTtqXWK9{wVk;^&m_Ed^A;4*!Ym@mv`q8xvOCs#!OQH4Bs0-VG`dU<W`nIaOhxN#3l"
        "H3gL3s2MOjs3yKPAKJ9+%d|M}ybenQp>yA#!~lh@Wu?7ZmD=d(l>cds3bN)|e^H1tf%-4*VD}IcC$Js-uz1~Q^wzVVHfBO^Fx4gD"
        "pAyS*BN9gdng%zFn1j#xlz9>FX!e4HmQ)>Y4xSI5^&|CGhYL~+76O^mb&yqj0?`a1!fvKp#~PvyxsTr@l6OTQ+=C~$%;ei?3;^(("
        "J1j)U0@+l>yd*3Lb?%Fyr#*UOb>`nos$Q1LJPsoUZ~YaCNI;nTL94-#o`}h(ubo$~1#B;He;f2VqT6ro74;-<?>4nL=mP}ez)#f}"
        "!=MlcP@@Z?-`jU^rr7V~1ROm+-HD@1#;FQrSHyz7JEiUoithu>KMNXEl}=`8LpkLm;OjJx9*A9RRk}9}zv<Qs97El1G>Q|C@8S4f"
        "TxOxq<Wm=8J{{$h;+<)E#Z$5+flIQZKx~7Q8Tp{U(V1l3P65Z?_;iW>2ryLU=&=z&@a}@Q0cN?`aif2O=<*Ql1^1G_k%r}|mk)K3"
        "Q*L95J5vgZ0mnyIw^`nY#A~S!Oq%PXP&5O4Q#HE<33b4uC96iuN;rQh;g*=FhpTPRp1|@VDAa2H>_I7SM)%RvAv_t}d+$R$cyll1"
        "jBsB_wlRhP#q?^7Z^B&}DM54;pPg}solE$uH?ZuS*Z?pR{ShS;u82-}PE|}(A&{7J5?71oUI(gW&5d4xpi#^;e7Tow%HT3ZcsXis"
        "042`}33XUV2LV)VS*E*#aYEPR%I^m_?O6&H`Z&28PbPK-JBXf@6E6O9_BPpdFlqX53%Sg;KEA2wD`40CuW;~Ev=BK|ZumIT)uIT0"
        "!aG4~=*W6V7pupw3FqJk_eY5k^G&s8@jbxb%z>C<ihEJ6k21Z%@t*i2M2hKe#1OLCW0Rk13sZrb?Lr+Qxhj<wMx?r^^&A<^vuoz;"
        "ZjSQ9_H>|`c18|5Va(=RD;Keqp=yho)tl4{b8xU_*P!+GlnOSZ^k!+dQ;<Rw|7;W$wm$Lu58{STLWHerA#tCK{aXD`BOm^5rs|N?"
        "7>ddbs#R$D2WPjCza)}V{~<ZJxZ4c|2gM}#dUjehubeBIizt$ca$ZqO4&s_-bal(WWE-g0fNSg!+<A(K$_t*&I6DUtujOMi!J_1j"
        "#j2Nj2)4CbMp=&qQ$+fR7C#}O^t0Nf0Aso`p|m@cJa)GCz|AsM**q!?4&099#yNPGry97yDIp7udS$z<sH{xl{<U045~0+n4e&05"
        "(LsA)ioNGTezRUd9MSrxti)HfE?9U9#RhgRRwDI>h1)wn0-WqtBZ){ftiK9a17~uf1oGU4w{37He}@Tq0ZgmxjiJV@2{AAg#padk"
        "Rp=rJjXO9wqmI6}Ixa6Cqyr;M_j<w>esvug!Rq273aViJvw|)0Cn)m9jNT1yj$DmU{m;QpirFnx80ACml+~SF)8bxn2lh63y$TLE"
        "oU;&%;^J)kz`IPCT-vM1ztv*r^yu{y5~BI%-iqIqL75WKPyCm9hpHgpqb<<2QM$T$1!Hv&Zizm}fBjE@RIru$GZKYsrPz#Y7qskv"
        ";AevSE-RNyR<VRq0zqi58^7ZUe9qz%kHHmgADFB+742x^KegrQ?ch?`MQZ*ar6Y%w*_NC(uzdyLv8}8wU$CNiu2aM{`!?^zPkN=x"
        ">LCDh+bUf2&;J1Tsxo;3N)WxUJ<v|oyOy&KRI<82S<&;6_XB9%;(DM!ykj|)%N1nwJa2s#k<@B6!h;T{L`2S8b-x4PRCWJ3$Q?FM"
        "xW;;YfX3Cx9IzHKj&7y3>Voauguy?5w92B96)76pweN|}(l`)jqP=zpJ^4V8P`T#EP)rt<ZAzi5Ayj-F`X$1IuT^LQWS-o5BN~O<"
        "BP@zew@78=)dU*f_&Dbip}8k_F5KsR2`JEJRiS|L4ZU9~qXp(Ao8OO+CX%kzvTj<~f%#u18;!oO;qv5Dvw<x+1<_gq_?1kR2{tHH"
        "rSRVf*+k_*aEL6o_VLXaGfV0<%A6jru{5w6U9~a`g3zj#uInGXn^FW1gn53mFW?5AJJ6z7y88#k43Hp_9rw=>-t_Jaq_->2cN1zk"
        "SeA;*kBZwoX@ER-A)h8SBbf_-L;}M0X=`?hu+ja;38B-KIs3yAe0#!3%gzxFa>|-?f2Q4C{kM2M_6|La2Xf;8*V$Gb3B<H3FOp8z"
        "T=u1WM5^6+LFPCLK{Z*6Zj{3NT=-D`m%-M;S-!>>yQ4kX^_>OC!_wAY%tguUSBq?`O$wV6e^#fe?P}=|540}bIuJTlJChzzF8^@j"
        "+GFvcjYr5bjoSw_bY50Q-iFNwgJFCl9e9e7=Jq|sq-FV19X3`2&sIek9Hw>KeE)5sHLI3aIl<6*8loE#5a&pZ;Z5apze0;wPs#sQ"
        "G}9KPQOIZ9dhT`rmx=6CeeD@Dw<Xbk4ufTxsAsHlvQTO82GT9g@OMNv{34)!GgyL!0sjL^O(8&)o)$*ssWw|12#cIvW8G!Z+~ew8"
        "1Y5*Nam^Cpi{UrX?pb3eiGXR0R8^88j#i$06%UZ~EX9$5;%&c#(N7?3gr`J>E76-9<sa7m)Pj)Z(?}m!!-dz!4@!q1{MnEaOBbQv"
        "IQe#4!fPup*<129t+ObkUWoRoZiHks)LBBkv6PydDhf9wqSli5#TIe(#{dfn3dYFv;aPFckQYi(Q+~iPLcZFb5daE@u!AegQ(MzQ"
        "Enn$*Ek5AGgkk9oCcAE&LtFsO@T9!UvRTThNgKj!bE%!xd&YI<iD$y^B<u-h4^|#6-kMLKOFG36^MEaqN|jC8#hx6{2uZJc0a@Cu"
        "C4iPtyvi4#r@lLNBFadv*_kZ-gby}xF%WWo3f@u5{d~}LXKhyjzAp3l3(3;zK4?rMqe@GRhkm1mZI$!pMe34SF>s%1O^?AzEv9+y"
        "WEq!2WI$8(wFa}9p=<?K@`(Rrgl)|#zqnc`^C{gVL=@m;?Xw4FPOg*f(zKoGvDTn1Im&e&yo^1yCPIx7?PbM5v~kXUC?_-}@rK_o"
        "A)1!uirg^Sg|?*knR_~xLhoGZ!nbQFh%E?^wkmmNAQvquwH?6zr|W?0HhD?qypi>|xGuuHn%1;SUB4H44dJm@)Ub1Ncg$R9hJ`~h"
        "gu=iwwmS_zkO{+=P>MaXDm&3Xoauj*4m|b=*T=}e8FB@V?rdICtPBibxHhm6+FSZ4t=8PZP-tqC)M>|=9dKKamC62V^4kbrd&m8U"
        "e7rm5lFbdCz|wn{{V4C=I;JUE0U0MG*0z;PSol)b{%l|khEu1F$SlaF_k;Fk6>$V#+sU*fon15Q8i>95DwygL6a1%<(*(O#fw)nz"
        "P`f*&oC7p8++hLrgl>|MZgMt(Opq!qeY+J~Yq55*ZM@~r!8i6#RT;RaDR6lv{hjHx_i`tfj90#YW9!1^o4CQKtkupZw~?Bpa&7xu"
        ")R)dTF{Ehxhl8c6SA^LnKPuVlj97@!Cc@|e&)06JY8T4BO1>ulk`N$$9q0CR%Yt3!beO7hc?%_6Te_*~0i5)tPA!4WGxFZ8A)DFm"
        "j{`X?va+|_v8<`b_@Kt*GBQdIGMhB(W{xXajS^_trVQx)At|&}Ok0c$2N`EeAspn~pG$(fI06@N)m}S+Ic=jPAH5H~L5xJnMZ)hC"
        "o#xS&_H~d(;|?%y%WtWpi}}hbNK0-}+-#??@xz+;zW%~oe<AXYncr!Rxkmwy6D76RVjcXED692U*Vi8fdk{lSTf3w9gLIShy@)&s"
        "WXocr+9Sx@m)RO@{w@}>n18rF%EM=Al~ZiFnPAZh;L2u-%FC84D_U<}>w?8m%9PCfXuTQNJ{YWbjujiiQ(6r24+G9MNnnH{HoYgN"
        ">b&yMDD+#TsJI|}ko>TYfW4J~fDr#4)#8&wX)(`<e)K}_Nl|tgb3k9tk={JMQ=jGF#`pmy*v>|)#GNaWJ^k7QWQ2w_4%Dq9ykM>E"
        "%f<ysV(alE6{XC?n!55z=1lrm%T%uqZ1}sDk}}2GR!Wo~3=T>cfWWcx<8f(a&Z38^rwMFfBht;mLniAfsX>d-oj*IMS;(^*x)t28"
        "m(m?F7*j-%2iRcC@&4IB6tmql^kI2pleGs5<yLrvfLL?A?LM^<B@}XxMAU@58w=UvDOUceu=VHGUcz|3RBb@K96BkefwIiz-Y6CH"
        "!>P1_{@igZ+n$T9C4rbF<;89>YM7qfug_El64ByNiua%-P|xY7%0Tk>e(Ic@35^aron<q7?V^f`d+JzY{BSqK{@FFVs}(%ka6AYP"
        "gls2c2hQXep|;+zesCIISxIUG8a%bG8z&uW4!4w0nGi}$S>5TwF^c6v8(GQIq$#Qp?P7^8lkL=1C-m+Wq_$Ho^K&RT)N_<N7$AjS"
        "z5(J&O?&A;5n;h`{JMU0NmB~U9>>W6^MMu8!{&tz*!<4lpmpAGsY)A`Ie(i98|;aDc}JAL5T0P`+dS*&@=k{I;Nx}lQQX-&Y~$70"
        "uN5eh*3#?y|8%+@jBWz`+Z^NFL1cm%p}bVsaCuck$~nbeZOx}|pAj8DiwcD3DY$WefZTZDZN{=qFg(H!R+dH$h9_xUy+7(kLuLTO"
        "(*eT{iGL>L{{(qmL#>nnP_&wx!HLogtG#85tShhRwAQ3yol#Vm)`3b~@111J@U>u|<iIt=&hH=$`n?r^DCM}GTn0LKm390Ded4Lg"
        "oly^&IQBR3Av_KK_wL9rY(XmiCBBL719U>|PU@T=jIeUXHtQjjVFCQkl@CbCBj(;F=ZEMF>sBg>(jz4*rRzUTSkRvvrrUssG|OhW"
        "1DH#GRE|I21JrZgR;IF;87FRD@<-E&NUEs0jAjjJeXW>g3Kg=d)HGv=!URqSHOFE#8*Dac!M$z;D{zxr3tx-*m-xhv4d0tDCW@4l"
        "_lJ;Q?mj9#s=J*#Lt1E8jF_&p5uonmSq^6Bd@H$U-0jI=dlpCQ9mdfwfq>w7xAR$12&(a^fC@DlL)tVI!T@!|2ktlcKn}$j%Q4G?"
        "Hu%zN?)(&+C+ac6^f8Oee;D~o7(lWHLINs~2_sGSz%I67)`pL^BlRYB@(rQ-8-XuODJM)(Gw1al)vZr4(Wz;NW7Z>`TjI2Q=@zNf"
        "M|Vi?!8w9*c@FFG!NhQ@oQ?WJla-_pLw>klnm)woL7iq%bSyW>c5OmpRp}HZ4`E|5v6P7w-BRB|@1qr;{_X^JJz+5kLCM+hsf=XW"
        "Q>||d4C~+ATZ8G2R__Pnfwm(BRtbH;gF*^V+U!;|q~PVR)*0||{;WvaogHvOx*-$uaPJUw4%LfK#5+=ZdV|#7tgkXZ<Ph!`i94lt"
        "oDvIBur4&JVyg*yNv>Nmc<_b4n;o#a_7pXGD0!xQiglx-@1vw;^D?3EU|P0&1j5~oExoJ(xteotoEf?uWCRO4zIX0SWCOurT5DBo"
        "C_}p>{xOE&5Us^CjG<&vD3cgMZ6`UHC_F4~7Bo+io%7nTHiYn2kY+H-yL3a2cy(L&5Mt!(BUQpI5R|9mNK+Ac6LmReonj|`LoV@7"
        "4ap@-b4#M_0bwbMdymN&h0@Mg==|9$VDV*^hBd2c`|lfzy*HI|X<sYD>2(9AVw@c<9wrO9o4txl^(CrFi`;rUCN%^u8#J1vEN?Vu"
        "xR}b*TBF$auBEn#?Ls3BKKkfN*nMiH64q>pQv|_h3WAp(6}w@pf$?3l!7)B;RHF>ww1|AN!|ABn?^T%GN{a8+qT=OTUyHg3(<-fD"
        "l9n7*KmR5n6JLH43_CxlZT8xLYGJ9gP~2z9nlYe;sZ3NR)Z^0sOs4Rv&TM*3s?!vxqqo#+Yy`0E%<coB=ru#@HxC}Co${Ovwv)fP"
        "(d}@;MQXpHeG@&zOd46ZE%y!^T_Kp9Qemw{cRQ<Q6>kEx@I7}8L|mb`dZ5ou*adq0m*W&IDH%6~H02Thi*;6UPYfm>5UOwF2H)J5"
        "=i{4lZ-TFvyzRtp2>Wx@Q-V4rCzlfGM;RFEtcmT+d11;-%jC%d-S5X2%mdD8H<L%!P`=98lAAJ<jS|?kRIZTqFjk{!G0rYDGTc*%"
        "C^6?}^Ls5tso-phyBIt9()E8ERzwEd8t`>6rQH(kfLCrU+bmtDD|+lQC)u571~eP571`f#&5f$hPS%Z2^#GRFa|STj$z>)m6r<Kd"
        "Xgf$?6Fw+|JA(wh+k8-nL<T%d#O$g3M>6|*>L49XULq?l4u!>B&$5gq^m&8*xl`)UfwievJ;lPB!3e2ruvn$4aau&$j=_SR`Kmtq"
        "Oc<~IKO1pi0+R@JLh~r7f)uZz7SLMC+|B{exQJg!ACSsf+wP5AC;#mMKRQL_?%xIqs3uPrOfhR$%-S3D8f!Bl3GQGnVmy#szcdo_"
        "+QlU9ekTdmOc(A~4-srDzWs&5UH*mb&+182+u{p}nL^JsKXy*D^w9~(5@pKwlF=d!ckZkw(gS~oa$IEYFiSiKqnJNX6d)ec{*+n@"
        "q$&BD?2#LMa|e)iACoU7r0GyOKFf>@;L%Y6R~i8ciQg{m2TvtIa3;0$@;ILJpv27t0M~Lz)%K!1)u%(8BQa1ke~_uSq|)fvP}m)%"
        "G?m9)$fVO;2z+w~%SStqI#4p_$1VSa0m-SBk@o8qGt1gfVY8-c*UWK)r8<Zqmt4zMZV;{iU5OvVCXK@sta7q?vFVO)HDaJXdAC4f"
        "=9^J5*p-70+B_*O9<)Dq%8yw+kXGjWLCktKpY=!jPN^<Uj?{BSCtT+CfNUBb_J2-?B*XcVz_$yqw}Y_r+RwS1h7B%Kf&DTcEZyx7"
        "3VxN7_P{Bt+Tt7Jh0}rrwuTJtguJyoV<QTjNc6+in11v%N9o2yUE$v&76K>R>ljX?B+RU;e91kfTIOVQzQz^eD$%*)6?lckF`i=N"
        "FsLhb!iO$RqXmc14vmwNU`L)URZ|=Rq~ld|hL8+iQIM4=De5V>Z&aVPd1-DnS}sc^e+?8wD4P)|(R^cHbO+~4rmBGQqf-oV+n*4#"
        "^PW!)56k~D7DGt8oiloO;Ow^2GpG=po-^pN9It_}`-cwC+)tsD2Tb85Z`2QgR_XUFpwu#omq+g4nNT4cr?(CkQk1VjZZL@pNq9%X"
        "_<r3T*_hB_7ou$TG<-#PL;!;x(}D<g@L+j6S6Lj*j4dPZf_C-7v4D)I+?KebeGLJ9P~N?XF&!9~tm-WIPpC0W;MS?})j@}I$bMqP"
        ";OMnWMwpgPicE)V$vmL`qD>kpU;S{SoiY_~YD0-#xZc@ANNt6_$fz*ER&g+4Cw(syRU}nkHV#!pJ&u!a#|~=-726ZgCN?)-e?C*F"
        "3R4PAM)2tJqi1)NJBU@bfpYy!H@wozz~aAoPw%mbwi#i>`R*U2CcrtCx_KkqZ<FH>Wi)38v|ahZ!k{0GSaeBAddCuBbt5+*Zq`#>"
        "^z2!}{fY7p^A^eK$LRj0pj(n2J_y#Lbi*}j!`<W0!DIu*&Dy2|15M&L;uR&zrKh$Za}v<6KPFX>8VzzA)7N@N=m(+xakztQ!TZ=|"
        "t@S8*^IG8-k!qPqKMVxB7X&h)<k7jDDH%0WG6F5ZU=?pI0i%erbm@uD32bG!<zMKvRmtk@-r2bXrHqGs<W3{(SnR!P9m7>X7*APK"
        "PD3JJn}fqv?)BzVj17gSAD#wKGS7n+*Ik6I=Fr5RM5U^k_A$p2+KkCkHjm+xuksKc%WeFN#Eo<{_Mao@S5{3Oh|GsDje7WGZZ?`D"
        "hR(kmVFa~_>NY`)(qWCEr<En72Na~Aoz(UbM)+41193v701KVbWpB8WO&0%#pn5vpxG`>6A>h~l;s>Gm8==BWj6#_Ds}pxbxk}Nk"
        "-oh5HgkGwbtb9pyra$28(S`Yiklz`|g36C};SXrPBt+gNY7E`EBOgD3td0>x-&+$;l*n7l{Lm{CiP%i27<v;PAu8*e(fo_?dNo=#"
        "GcjLzVGEef;LcyG@6I6FIKRM$JN7=*5*MkHEk_1Tq4I>u`_%&iN?`di({W8T?fXLo0;3+Y1gSC}AL{4z3gX*ABE8ThChqw$ra^Vu"
        "A1U3&5O*3WU4K(@BubTpK{nSN?ma8ZYndS-Ay5ZaeBZB#M=w%o1z2!Mef9q2-&C;PZ|*;;L7xx#kmA1^YA)4T>b_q<fp~uZ2gH4w"
        "o%B@SD43BRRA4{dK;`;H*~3X<ZW`yi4w*?h2&ux_xniWHA5t`?!><b!dIer|KBaaAE~B5Cr1`KNIIHD84+F^xV7_KWX8%D~qrM@9"
        "!i?wQjcehX%!Mum`{bH1hO#o0F8t6+$r=;TDdx@uVl6QTnRN)Yms7Jb)nA`IC{N%DDPs!)>gN)!e(;0-aqI)k2QMnBoai=|TW1M!"
        "PctlXKjw1ckaey29=RID<{tZsNqQd!&V}xzJ&qO$XLkrh@cJh|&>_)zZub;>Hq%Nq&K26=DM$4F1n+PUDioKzmHD@V3i;l8euM4y"
        "`78tPLke*AfyqivQ`jf~A3SB>_)y@r(G3Z&?NNN8ZoT?VE7<y?9rs7JZg;z8J4agDRFENmwG7AiF`RbM%I9e9Ai2mN45l>{-4Z7s"
        "cakmUp9fDQjFjD}?ng67#)eqwHu4?7wmro}<Wz6m!Fb^QxC6AoC*S7pKI%3GtrMRJX!+`=hftF`DV<$j#s+IMMR`<Msz7VC;%0c?"
        "k+YM-2!|Pdq+V+<fpLd_@NbGbaaiYpSN>$5#EpkXB3)b&Nxvj8;h3J|W3BkY<D=UbfsU)aYX{FoZR>>6I^-NAP?k<lU=-cb@F$w>"
        "Qzt=HAmkIO8F6+j*VT{c(wpy(GZVs|jX^dtJG+VhHe6<jxj8UJE)f<i0R7JUkKyxhln^bk?354;=}t5Hl7E_0s^J{}8>fk;H}%d{"
        ";6QY-OHKV^%v>A%vevAy1tsR@TS(;})`?uv!{DZhvWQ6(JLS{PUHxA6;Z2<&S|~S>KO3u%@69V~vv%<d)#-|Brr5{eM%rN)uI(%c"
        "j3Dt3$8Qk@Ce0~v^AB#FaA~y0IK;rNgj4x{XJOs2nEp-Zts1(^Ytbdb_a(8ol=q*v<eIxmj><(D&N{kqy(;=z1_VT&bxf%wJ}P$h"
        "nc_D~(j#SsK#$y6+IX^)K+$!*(c?@OOddK79n4nw;4O@52tZRj4IN<eq2|Wq3uk?^J^%vTOt?mcNq{0e?G_`SkJzx^{9Etg*%~(y"
        "_e{8(8x?jD1k&lEeHq{Q!B{10Mu06JxuC~F<=&jC71R-{e28u1<Fr&BQ=43}07s?H+Mpe9&Pa$}Umva6d&4@?UGx5sZsA<cpuZ}S"
        "0cUmN{jwr57co&n-+4&|@#;ki!kN*Wf~xmmC!EDUc<NT@gYIeOuf;Y&*3i@N*sghqca(2f49O=E&a@b|ViEk{xgMvN2KLsfxz47V"
        "Lm^CS6hTouN`qaezhN}OlIh76Gany#{>Ldh+{=WveqSDcE&YR-R?bXlWCRgA-zA2yaXP8ljtDl%SelX)>}a`$P*gBbh?BNPt{W)F"
        "yK(<4nnrTG5jQ+TEK-!fA6R7+nJ8zqGdxo%pS=D?vvWDc0@+Ob58b+*vW@^#NKRLX=5#UgwRA9i><4FeIEio}@XQg;v^eWMnQK#("
        "Q=#%Zk2T2Mr`xf*r1C~chfX?BMbyHJIU4fhWoF~ZPrH>(Dvl*a?uB^pkyW5nW2&=C5sBP9Z{_Zz1<cgKDp%j&z=4eo=CTw}r@@Zt"
        "4UPfL3uI3xqj;g8t|j(6Q<hm8qsxgo=WKTwP<kTWWJ)1UiN$%6Vs$>*s(4lg9Tx7C-bvQ}NB92*19(;Gncn3?5hbt_fJ)MyCc;or"
        "_G0Ym!Tk1IV~o;4JtNeW`vi$kON{P4_IBmFl|j?imQB)PRMuQtdPN{(S41K+57fvlJUA>1rRGv0-@6&p0u*cJ$<$HJV26c<5{gjK"
        "15|+wr$i~?wHr6~kgs~n1}*NmyZe@H5t))QS4D>GPQx-LL`WsU5b;!ixt?S755G3pl#jT1eSJ1hI>r(>UvG9ESF(;la$p?ao(qA?"
        "d_?GG!i)Q{2Q2%PP`xu@P71=Dxf@G!<Ag(+tQyxm3LK>uRmM%u)MNul5*IGI4&mhjY@QJE*U+IcI?I~1kFicWW~WCD+JFwo?~{sc"
        "qXrX+*Xeg?dzx_gM3qd`+^4q|vSwYJ3{d3nxR?5XQK=+*iwVS0?LMS3zJfx>?1-$490x=~jk8Y_*oCPEWXB|2_&!2Oy!dxRkF1(0"
        "UO4$>PL$V=XDe(W@fdw3%O0LA@(_Bp`P4?-5k|Omut)H-qJus2<2Zdo)eLh&&UT>!9()shvt&hNc6os_1*ZW|f$g&EuwSuZ?leuA"
        "QmI)e5PA|+Ov~~)3<}Zn^GGpE2iWQbvhZMo%vUdDq*8-}J)51Zi}a+2d{v)nK<m?r3XS#Qv^7HN<NY|oDM)jt_>5EM6DA*sD22c9"
        "k^Zc(GAg>wzo_U~t*5Yoc&E!V4Tqb|YeKX*3-T^qpE73IutNpJ^hYz{_4+uS=!3J9!he`d`>ZU@llh3JlcngOgFN|(nYaO_sT|It"
        "67tEaLc#?sXTr!G8|Ty0;jqE>KvDjY;CJquksK#XthZlbNqXT9cJXm&V}$)+82Q1u!*85g(t7R2^0o$}h7YOaE9g9AZo&--;GHTq"
        "8zaK(%&T_G<g91$|A^EER87dFHlycc$qM*s<Uh%&Crgr8OD_#&G2!XkvFVj|_i@G7bJH_%sp5ei^)<s*DYe)s2SQe|gB}&bj$j*i"
        "w4qEpDaqCZ!I|ei!-(k|_G$HT9FT=n*xBvHk{#cch{=ZsvlCe+-}W2qA}E0};yI_>Z``nU$6jZI@f3t!?AeACwFHJRJbiWs-t`Mh"
        "Ql|4>=)l_Sn3(6E1ofkDsTO-Y<bzLl9%vSxA{kR9e#-Ad8%4O%b<sG_1MStfK#B)CQX*(Lc|Z5W19<AH?ljV^5Ki_*bZs~xLrPXJ"
        ";rVgA(HT{HmU5-XJ@c8CNTUts!%pz47*N!ey$1D+rTp=COX#y;ssR;pI?>__Q+$gC;Ot_)6yf-fsqBkAoGmw`3Z~b@331WEMZ)gC"
        "C|H=!ixvtLSIpfP4?7%&P^~pabC+;H=5j`%XfWeb!xpIIbMB`FD&rJwtAJVB^jN~B()&_EvHm!TT^sS-6(`nX9N&q?1kV?<`0(Eh"
        "HB5qkK>}R<BgiTW0#AvTf8ZSpC!wc*>B!EsNXU7EGr^iWy<%XS_4rmF7_a#_9H4;|<`FGcrL);NgK}l3VKolpuO;<B>A=5IuMMc`"
        "U)c^hD|wNf8}6AU$}=@`+EI%d>|(D4n;mtmPQ|yyJc}MHK>C^~w83Zb%Q3I9bzUUliL&9sT6G_okd4a*j&PWj3E?jLP?7}!-MPZ%"
        "!!I@r#1CXVgizzB%fK?Ac<C7ndLV;JvuZEdykiUj{qdl%bLOP>X8^)jyG0b?F9+}40)~5qFvLTDI;Xbqyl8JTt{pr{?UXVts3kp3"
        "9MSxiUaK40j^bYiR<Mt>3rFsz##p&3KJBqgk;0ZjtHFlLRK6HM46KD-dE-o1-fJ+Lm*gkHMH7I*2SW*GO@wl!-mzaIb=HGXqR0FV"
        "8PKy#QN@a1?|nA+A*ITT9l>R6k@Qpf%l?Ql<V41M=~+kKx?+QVFE${#6CPB9Ax@~Xc*`Zmkf62U%z4cg$q6RF)x>aEg<0oUF+_8L"
        "Q-kI>s=PF8F;3;6=|O9DN>k*7Ga^+FQL652di`^rRu~8uFt?}Y8Zd%eJI_eK|9fC6vq+P32HSVpRe{Joso4O>BrJ0*hQiXvze&iH"
        "*--<1bTc`lawIbwIHZ8cAznHY;R@+rn;k&X*i3qob+o{}i1TK-RMFlhy%+_A6Pf_6E&6T&=AUbghDZMyatokjIUh+FDZ-ahDNRt)"
        "JD*Yo2cfkGVekEX_yU~kF)MOqyTQ6%LI<3Ol5fCz9EVuB6V03|w6~j7+sBXQmVHHe2Y2`<{5S<RVeYJCIQt*PdKjWYW$@B1o_9N}"
        "Zsf>BB8Bd>5s#P1_G>(pR(`Y^J0VcnoJUBz-+U*Ap9g4P7!ONY%}aX!7NbRLNDsiec!(hVN95xF(2<?18qQc7u0bF5K*E&S!x}LE"
        "NZm3oLniMxjrm4}aULhi2MxsjX9i0O%>P)4eelW;fD!b_FrDcC_d(BPgWl8(f;G~YS;Vniv(+)1{f*onyFAa<@;?Y7ixrW_-;ard"
        "37AngyZf=*yDd91q+JBux!@ez!6m0h(O%mdCqg2_uBJNp{{vl(LTd"
    ),
)


if __name__ == "__main__":
    check_polynomials()
    check_catalogue()
