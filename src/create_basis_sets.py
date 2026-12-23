import basis_set_exchange as bse

numberToSymbol = {
    1 : "H", 2 : "He",
    3 : "Li", 4 : "Be", 5 : "B", 6 : "C", 7 : "N", 8 : "O", 9 : "F", 10 : "Ne",
    11 : "Na", 12 : "Mg", 13 : "Al", 14 : "Si", 15 : "P", 16 : "S", 17 : "Cl", 18 : "Ar",
    19 : "K", 20 : "Ca", 21 : "Sc", 22 : "Ti", 23 : "V", 24 : "Cr", 25 : "Mn", 26 : "Fe", 27 : "Co", 28 : "Ni", 29 : "Cu", 30 : "Zn", 31 : "Ga", 32 : "Ge", 33 : "As", 34 : "Se", 35 : "Br", 36 : "Kr",
    37 : "Rb", 38 : "Sr", 39 : "Y", 40 : "Zr", 41 : "Nb", 42 : "Mo", 43 : "Tc", 44 : "Ru", 45 : "Rh", 46 : "Pd", 47 : "Ag", 48 : "Cd", 49 : "In", 50 : "Sn", 51 : "Sb", 52 : "Te", 53 : "I", 54 : "Xe",
    55 : "Cs", 56 : "Ba", 57 : "La", 58 : "Ce", 59 : "Pr", 60 : "Nd", 61 : "Pm", 62 : "Sm", 63 : "Eu", 64 : "Gd", 65 : "Tb", 66 : "Dy", 67 : "Ho", 68 : "Er", 69 : "Tm", 70 : "Yb", 71 : "Lu", 72 : "Hf", 73 : "Ta", 74 : "W", 75 : "Re", 76 : "Os", 77 : "Ir", 78 : "Pt", 79 : "Au", 80 : "Hg", 81 : "Tl", 82 : "Pb", 83 : "Bi", 84 : "Po", 85 : "At", 86 : "Rn",
    87 : "Fr", 88 : "Ra", 89 : "Ac", 90 : "Th", 91 : "Pa", 92 : "U", 93 : "Np", 94 : "Pu", 95 : "Am", 96 : "Cm", 97 : "Bk", 98 : "Cf", 99 : "Es", 100 : "Fm", 101 : "Md", 102 : "No", 103 : "Lr", 104 : "Rf", 105 : "Db", 106 : "Sg", 107 : "Bh", 108 : "Hs", 109 : "Mt", 110 : "Ds", 111 : "Rg", 112 : "Cn", 113 : "Nh", 114 : "Fl", 115 : "Mc", 116 : "Lv", 117 : "Ts", 118 : "Og"
}

def get_Basis_NoSpherA2(basis):
    out = ""
    elements = [int(x) for x in basis["elements"].keys()]
    last_element = 118
    for element in range(1, last_element + 1):
        out +=  f"{numberToSymbol[element]}\n"
        if element not in elements:
            out += "\n"
            continue

        shells_dict = {}
        # from the core outwards, as in the other sets: the exchange sorts them anew when it takes shells apart
        for shell in sorted(basis["elements"][str(element)]["electron_shells"], key=lambda s: -max(map(float, s["exponents"]))):
            am = shells_dict.setdefault(shell["angular_momentum"][0], {"exponents": [], "coefficients": []})
            am["exponents"].append(shell["exponents"])
            am["coefficients"].append(shell["coefficients"][0])

        func = 0
        for ang_mom in sorted(shells_dict.keys()):
            for exp, coef in zip(shells_dict[ang_mom]["exponents"], shells_dict[ang_mom]["coefficients"]):
                for e, c in zip(exp, coef):
                    out += f"0, {ang_mom}, {float(e):<15.11f}, {float(c):.11f}, {func}\n"
                func += 1

        out += "\n"
    return out

import os

basis_sets_dir = os.path.join(os.path.dirname(__file__), "..", "basis_sets")

# name -> exact on-disk filename (preserved so the C++ BasisSetConverter picks
# up the same basis under the same internal identifier as before).
targets = {
    "6-31G(d,p)": "6-31G(d,p)-basis.csv",
    "6-311G(d,p)": "6-311G(d,p)-basis.csv",
    "6-311++G(2d,2p)": "6-311++G(2d,2p)-basis.csv",
    "x2c-SVPall": "x2c-SVPall-basis.csv",
    "x2c-TZVPall": "x2c-TZVPall-basis.csv",
    "x2c-TZVPPall": "x2c-TZVPPall-basis.csv",
    "admm-1": "admm-1.csv",
    "admm-2": "admm-2.csv",
    "admm-3": "admm-3.csv",
    "aug-admm-1": "aug-admm-1.csv",
    "aug-admm-2": "aug-admm-2.csv",
    "aug-admm-3": "aug-admm-3.csv",
    "aug-cc-pvtz-rifit": "aug-cc-pvtz-rifit.csv",
    "aug-cc-pwcvdz-rifit": "aug-cc-pwcvdz-rifit.csv",
    "cc-pwcvdz-rifit": "cc-pwcvdz-rifit.csv",
    "cc-pvdz-f12-optri+": "cc-pvdz-f12-optri+.csv",
    "cc-pvtz-f12-optri+": "cc-pvtz-f12-optri+.csv",
    "cc-pvqz-f12-optri+": "cc-pvqz-f12-optri+.csv",
    "dgauss-a1-dftjfit": "dgauss-a1-dftjfit.csv",
    "dgauss-a1-dftxfit": "dgauss-a1-dftxfit.csv",
    "dgauss-a2-dftjfit": "dgauss-a2-dftjfit.csv",
    "dgauss-a2-dftxfit": "dgauss-a2-dftxfit.csv",
}

for name, filename in targets.items():
    # one contraction per shell: combined s/p shells and general contractions lose all but their first column otherwise
    basis = bse.get_basis(name, uncontract_spdf=True, uncontract_general=True)
    out = get_Basis_NoSpherA2(basis)
    with open(os.path.join(basis_sets_dir, filename), "w") as f:
        f.write(out)
    print(f"Wrote {filename} ({name})")