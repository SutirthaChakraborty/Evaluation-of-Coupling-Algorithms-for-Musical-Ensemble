import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
def circle(phi, r_val, theta):
    return np.array([r_val * np.cos(theta), r_val * np.sin(theta)])

def swarmalator(phi, t_state, ax):
    num_osc = len(t_state[0])
    del_theta = np.zeros([1, num_osc])
    del_r = np.zeros([1, num_osc])
    c = 1
    J = 1
    delta=0.01
    for i in range(num_osc):
        diff_phase = 0
        diff_r = 0
        for j in range(num_osc):
            if (t_state[0][j] - t_state[0][i]>0.0000001):
                if t_state[0][j]>50:
                    t_state[0][j]=50
                diff_r += (t_state[0][j] - t_state[0][i]) / abs(t_state[0][j] - t_state[0][i]) * (
                        1 + J * np.math.cos(t_state[1][j] - t_state[1][i])) - (t_state[0][j] - t_state[0][i]) / abs(
                    t_state[0][j] - t_state[0][i]) ** 2
                diff_phase += np.math.sin(t_state[1][j] - t_state[1][i]) / abs(t_state[0][j] - t_state[0][i])

        diff_r /= (num_osc - 1)
        diff_phase /= (num_osc - 1)
        # consider vn = 5, wn=2
        del_r[0][i] = 5 + diff_r
        del_theta[0][i] = 2 + c * diff_phase

    del_all = np.append(del_r, del_theta, axis=0)
    t_state += del_all * delta

    # create a point in the axes
    points = []
    for i in range(num_osc):
        x, y = circle(phi, t_state[0][i], t_state[1][i])
        points.append(ax.plot(x, y, marker="o")[0])
        points[i].set_data([x], [y])
    return points

def kuramoto(phi, t_state, ax):
    num_osc = len(t_state[0])
    del_theta = np.zeros([1, num_osc])
    wn = np.zeros([1, num_osc])
    K=1
    delta = 0.01
    for i in range(num_osc):
        diff_phase = 0
        # Government equation
        for j in range(num_osc):
            diff_phase += np.math.sin(t_state[1][j] - t_state[1][i])
        diff_phase /= (num_osc - 1)
        t_state[0][i]=t_state[0][i] + K * diff_phase*delta
        t_state[1][i] += (t_state[0][i] + K * diff_phase)*delta

    # create a point in the axes
    points = []
    for i in range(num_osc):
        x, y = circle(phi, 150, t_state[1][i])
        points.append(ax.plot(x, y, marker="o")[0])
        points[i].set_data([x], [y])
    return points

def janus(phi, t_state, ax):
    num_osc = len(t_state[0])
    del_theta = np.zeros([1, num_osc])
    wn = np.zeros([1, num_osc])
    beta=10
    sigma=10
    wn=5
    vn=5
    delta = 0.01
    for i in range(0,num_osc):
        if i-1==0:
            j=num_osc-1
        elif i+1==num_osc:
            j=0
        else:
            j=i
        t_state[0][i] += (vn + beta*np.sin(t_state[1][i]-t_state[0][i])+sigma*np.sin(t_state[1][j]-t_state[0][i])) * delta
        t_state[1][i] += (wn + beta*np.sin(t_state[0][i]-t_state[1][i])+sigma*np.sin(t_state[0][j]-t_state[1][i])) * delta

    # create a point in the axes
    points = []
    for i in range(num_osc):
        x, y = circle(phi, 150, t_state[1][i])
        points.append(ax.plot(x, y, marker="o")[0])
        points[i].set_data([x], [y])
    return points

def flock(phi, positions, ax):
    num_osc = len(positions[0])
    global velocities
    if len(velocities)<1:
        velocities = np.random.rand(2, num_osc)
    move_to_middle_strength = 0.1
    middle = np.mean(positions, 1)
    direction_to_middle = positions - middle[:, np.newaxis]
    velocities -= direction_to_middle * move_to_middle_strength

    separations = positions[:, np.newaxis, :] - positions[:, :, np.newaxis]
    squared_displacements = separations * separations
    square_distances = np.sum(squared_displacements, 0)
    alert_distance = 40
    far_away = square_distances > alert_distance
    separations_if_close = np.copy(separations)
    separations_if_close[0, :, :][far_away] = 0
    separations_if_close[1, :, :][far_away] = 0
    velocities += np.sum(separations_if_close, 1)

    velocity_differences = velocities[:, np.newaxis, :] - velocities[:, :, np.newaxis]
    formation_flying_distance = 100
    formation_flying_strength = 0.125
    very_far = square_distances > formation_flying_distance
    velocity_differences_if_close = np.copy(velocity_differences)
    velocity_differences_if_close[0, :, :][very_far] = 0
    velocity_differences_if_close[1, :, :][very_far] = 0
    velocities -= np.mean(velocity_differences_if_close, 1) * formation_flying_strength

    positions += velocities
    positions[0][0]= 100 * np.cos(phi)
    positions[1][0] = 100 * np.sin(phi)

    # create a point in the axes
    points = []
    for i in range(num_osc):
        x = positions[0][i]
        y = positions[1][i]
        points.append(ax.plot(x, y, marker="o")[0])
        points[i].set_data([x], [y])
    return points

if __name__ == "__main__":
    global velocities
    velocities = []
    num=10
    # position, phase, velocity, algle velocity
    t_state = np.random.rand(2, num)
    t_state[0] = 2 * t_state[0]
    t_state[1] = 2 * np.pi * t_state[1]
    # init the figure axis
    fig, ax = plt.subplots()
    ax.axis([-200, 200, -200, 200])
    ax.set_aspect("equal")
    N = len(t_state[0])

    ani = animation.FuncAnimation(fig, flock,
                                  fargs=(t_state, ax),
                                  interval=2,
                                  frames=np.linspace(0, 2 * np.pi, 360, endpoint=False),
                                  blit=True)
    plt.show()
