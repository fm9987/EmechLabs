import numpy as np
## Series
def main():
    msg = ["These are the numbers obtained for the resistors in series: \n"]
    Res = {
        "4":[[4.351,4.35,4.351,4.351,4.351],[0.595,0.596,0.596,0.596,0.596],[12.8,12.9,12.8,12.9,12.8]],
        "5":[[4.45,4.44,4.45,4.45,4.45],[0.496,0.495,0.494,0.495,0.495],[10.7,10.7,10.6,10.6,10.6]],
        "1":[[2.712,2.707,2.709,2.712,2.712],[2.241,2.241,2.241,2.241,2.241],[48.4,48.4,48.4,48.5,48.3]],
        "2":[[3.772,3.772,3.773,3.772,3.772],[1.176,1.177,1.177,1.177,1.176],[25.4,25.4,25.4,25.4,25.4]]
    }

    # To find, mean of V12, V23, and i0 for all of them
    R2 = 50*10**3
    Meas = {    
    }
    R=[]
    # Resistor: V12, V23, i0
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
        
        R1  = temp[0][0]*1e6/temp[2][0]
        eR1 = np.sqrt((temp[0][1]/(temp[2][0]*1e-6))**2+(temp[2][1]*1e-6*temp[0][0]/(temp[2][0]*1e-6)**2)**2)
        V23 = R2*temp[2][0]*1e-6


        Meas[i]=temp
        str1 = f"V12 {temp[0][0]:.5f}+-{temp[0][1]:.5f} V, V23 {temp[1][0]:.5f}+-{temp[1][1]:.5f} V, i0 {temp[2][0]:.5f}+-{temp[2][1]:.5f} microA"
        str2 = f"From the measurement we get the e_p for each: V12 = {temp[0][2]:.5f} V, V23 = {temp[1][2]:.5f} V, i0 = {temp[2][2]:.5f} microA"
        str3 = f"The e_i for them are 0.0225 V fro V12 and V23, while it is 1.45 microA for i_0"
        str4 = f"The e_b instead is 5e-5 V for the Voltages, and 5e-3 microA for the current"
        str4 = f"R1 = {R1*1e-3:.5f} +- {eR1*1e-3:.5f} kOhm\n"
        R.append(R1)
        msg.append(f"Resistor used for the calculations is {i}")
        msg.append(str1)
        msg.append(str2)
        msg.append(str3)
        msg.append(str4)
    
    return msg