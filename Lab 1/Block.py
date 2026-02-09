import numpy as np
import pandas as pd

def main():
    data = pd.read_csv("EMECH_LAB_1.csv")
    msg = ["These are the numbers obtained for the Aluminum block: \n"]
    Codes = {
        "H1":0,
        "H2":1,
        "L1":2,
        "L2":3,
        "L3":4,
        "D":5,
        "W":6,
    }

    Meas = {

    }
    t = 2.093
    eb = 0.005

    for i in Codes:
        row = data.iloc[Codes[i],1:].dropna()
        row = pd.to_numeric(row, errors='coerce')

        mean = row.mean()
        ST = [(i-mean)**2/19 for i in row]
        std = np.sqrt(np.sum(ST))/np.sqrt(20)
        es = std*t
        et = np.sqrt(es**2+eb**2)

        Meas[i] = [mean,et] # Measurement, total error
        str = f"{i} has values: {i} = {mean:.4f}+- {et:.4f} (std = {std:.4f}, es = {es:.4f}, eb = {eb:.4f})"
        msg.append(str)

    # To calculate the volume we divide block in 2 then
    # Subtract the volume of the empty cylinder:
    # Volume 1 = L1*H1*L2
    V1 = Meas['L1'][0]*Meas['H1'][0]*Meas['L2'][0]
    # Error Volume 1 = sqrt((eL1*H1*L2)**2+(eH1*L1*L2)**2+(eL2*L1*H1)**2)
    eV1 = np.sqrt((Meas['L1'][1]*Meas['H1'][0]*Meas['L2'][0])**2+(Meas['H1'][1]*Meas['L1'][0]*Meas['L2'][0])**2+(Meas['L2'][1]*Meas['L1'][0]*Meas['H1'][0])**2)
    # Volume 2 = L2*(H2-H1)*L3
    V2 = Meas['L2'][0]*(Meas['H2'][0]-Meas['H1'][0])*Meas['L3'][0]
    # Error Volume 2 = sqrt((eL2*(H2-H1)*L3)**2+(eH2*L2*L3)**2+(eH1*L2*L3)**2+(eL3*(H2-H1)*L2)**2)
    eV2 = np.sqrt((Meas['L2'][1]*(Meas['H2'][0]-Meas['H1'][0])*Meas['L3'][0])**2+(Meas['H2'][1]*Meas['L2'][0]*Meas['L3'][0])**2+(Meas['H1'][1]*Meas['L2'][0]*Meas['L3'][0])**2+(Meas['L3'][1]*(Meas['H2'][0]-Meas['H1'][0])*Meas['L2'][0])**2)
    # Volume cyl = pi*(D/2)**2*H2
    V3 = np.pi*(Meas['D'][0]/2)**2*Meas['H2'][0]
    # Error Volume cyl = sqrt((eD*pi*D*H2)**2+(eH2*pi*D**2*0.25)**2)
    eV3 = np.sqrt((Meas['D'][1]*np.pi*Meas['D'][0]*Meas['H2'][0])**2+(Meas['H2'][1]*np.pi*Meas['D'][0]**2*0.25)**2)
    # V tot = V1+V2-V3
    V_tot = V1+V2-V3
    eV = np.sqrt(eV1**2+eV2**2+eV3**2)

    # Density = mass/Volume
    d = Meas['W'][0]/V_tot
    # Error density = sqrt((eM/V)**2+(eV*M*V**(-2))**2)
    ed = np.sqrt((Meas['W'][1]/V_tot)**2+(eV*Meas['W'][0]*V_tot**(-2))**2)

    str = f"From our aluminium block we get: Volume = {V_tot:.3f} +- {eV:.3f} mm^3 , Mass = {Meas['W'][0]:.3f} +- {Meas['W'][1]:.3f} g, Density = {d*10**6:.2f} +- {ed*10**6:.2f}kg/m^3"
    msg.append(str)
    return msg

# for i in main():
#     print(i)