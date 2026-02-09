import numpy as np

## Parallel
def main():
    msg = ["These are the numbers obtained for the resistors in Parallel: \n"]
    Res = {
        "4":[[4.97,4.96,4.97,4.97,4.97],[4.97,4.97,4.96,4.97,4.97],[121.6,121.7,121.6,121.7,121.6]],
        "5":[[4.97,4.97,4.97,4.97,4.97],[4.96,4.97,4.96,4.97,4.97],[118.9,118.9,118.9,118.9,118.9]],
        "1":[[4.97,4.96,4.97,4.97,4.97],[4.97,4.96,4.97,4.97,4.96],[195.1,195.1,195.2,195.1,195.2,0.05,195.1]],
        "2":[[4.97,4.96,4.97,4.96,4.97],[4.97,4.97,4.97,4.97,4.96],[140.4,140.4,140.3,140.3,140.3]]
    }


    # To find, mean of V12, V34, and i0 for all of them
    Meas = {
    }
    R2 = 50*10**3
    eR2 = R2*0.01
    R = {
        "4":[338847.35202492215,38305.70071585446], 
        "5":[418045.11278195475,57009.85478880574], 
        "1": [56000.0,1740.9171562416743],
        "2": [148511.81102362205,8524.188828296159]
    }
    # Resistor: V12, V34, i0
    for i in Res:
        temp = []
        for j in range(len(Res[i])):
            row = np.array(Res[i][j])
            m = row.mean()
            ep = 2.776*np.sum([(k-m)**2/4 for k in row])/np.sqrt(5)
            if j != 2:
                ei = 0.0225
                eb = 5e-5
            else:
                ei = 1.45
                eb = 5e-9
            e = np.sqrt(ep**2+eb**2+ei**2)
            temp.append([m,e,ep])
        i1 = temp[0][0]/R[i][0]
        ei1 = np.sqrt((temp[0][1]/(R[i][0]))**2+(R[i][1]*temp[0][0]/R[i][0]**2)**2)
        i2 = temp[1][0]/R2
        ei2 = np.sqrt((temp[1][1]/R2)**2+(eR2*temp[1][0]/R2**2)**2)
        ei = np.sqrt(ei1**2+ei2**2)
        Meas[i]=temp
        str1 = f"For resistor {i} we get: V12 {temp[0][0]:.5f}+-{temp[0][1]:.5f} V, V34 {temp[1][0]:.5f}+-{temp[1][1]:.5f} V, i0 {temp[2][0]:.5f}+-{temp[2][1]:.5f} microA"
        str2 = f"And the Precision uncertainty for all of them are: e_V12 = {temp[0][2]:.5f} V, e_V34 = {temp[1][2]:.5f} V, i0 = {temp[2][2]:.5f} microA"
        str3 = f"The e_b and e_i are the same as in the series one, so look them up there"
        str4 = f"The calculated current i0 was: i0 = {(i1+i2)*1e6:.5f} +- {ei*1e6:.5f} microA\n"
        
        msg.append(f"Resistor used for the calculations is {i}")
        msg.append(str1)
        msg.append(str2)
        msg.append(str3)
        msg.append(str4)

    return msg
