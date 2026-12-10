"""Compare a few assumptions without changing the dashboard."""
from .engine import experiment
if __name__ == '__main__':
    print('heat,fee,mean_gain,p10,p90,positive_share')
    for heat in [0,25,50,80]:
        for fee in [0,35,100,200]:
            result=experiment(heat,fee)
            print(','.join(map(str,[heat,fee]+[result[k] for k in ['mean_gain','p10','p90','positive_share']])))
