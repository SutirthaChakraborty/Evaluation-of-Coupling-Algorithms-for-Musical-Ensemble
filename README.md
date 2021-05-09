# Evaluation of Coupling Algorithms for Musical Ensemble
 
We evaluated four different algorithms  for understanding which algorithm can be used for synchronizating Robots with multiple human during an orchestra. 
The algorithms are 
1. Kuramoto Oscillators
2. Swarm Optimization
3. Janus Oscillators
4. Flock Algorithm

The main idea was to consider humans as individual independent oscillators. And our Robotic System as another virtual musician trying the synchronize with other Oscillators. 

We evaluated on URMP dataset. It contains 

a) *11 DUETS*

b) *12 TRIOS*

c) *14 QUARTETS*

d) *7 QUINTETS*

The folder 'audioBeatsTime' contains the time of time of the beats for each files. 

CODES: 
--------

i> *codes/AlgorithmTest.py* - Contain the algorithms

ii> *codes/PersonDetect.py* - Detect number of person present in the frame

iii> *codes/PoseModule.py*  - Get pose estimated of each person

iv> *codes/main.py*  - Main file to run


Results
----------
