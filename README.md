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

Method
----------
We tried to count the number of people from the first few frames. 
![Counting Musicians](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/Output/count.gif)

Once we found out the number of musicians playing the performance, we use Pose Estimation to store their movements. Using Optic Flow, we convert the individual musician's motion to one independent Oscillator. 
![Pose Estimation](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/Output/pose%20estimation.gif)

We use the four coupling Oscillator concept to mutually synchronize them to understand the tempo of the music.  ('Musician 4' is our robot)
![Oscillatory Interpretation](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/Output/Phase%20Oscillator.gif)


Algorithms used to study
----------------------
Flock Equation
![Flock Equation](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/equation/Flock.PNG)

Janus Equation
![Janus Equation](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/equation/Janus.PNG)

Kuramoto's Oscillator
![Kuramoto Equation](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/equation/KuramotoEqtn.PNG)

Swarm Oscillator
![Swarm Algo](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/equation/swarm.PNG)




Results
----------
We compare the performance of the output of these different algorithms.
![Output](https://github.com/SutirthaChakraborty/Evaluation-of-Coupling-Algorithms-for-Musical-Ensemble/blob/main/Output/output.jpg)

Conclusion
-----------------

Swarm and kuramoto have good result, followed by Janus. 
