####################################################################################
#
#  Filename    : EvtGenNtuplizer.cc
#  Description : Make an accuracy plot with offsets and angles of HGCAL 
#                module components w.r.t. baseplate components
#  Author      : You-Ying Li [ you-ying.li@cern.ch ]
#  Modified    : Pei-Zhu Lai [ laipz@ihep.ac.cn ]
####################################################################################


import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


def make_accuracy_plot(data):

    """
    rel_sensor_X : relative X of sensor w.r.t. baseplate [unit : mm]
    rel_sensor_Y : relative Y of sensor w.r.t. baseplate [unit : mm]
    rel_pcb_X    : relative X of pcb w.r.t. baseplate    [unit : mm]
    rel_pcb_Y    : relative Y of pcb w.r.t. baseplate    [unit : mm]
    rel_sensor_angle : relative angle of sensor w.r.t. baseplate [unit : degree]
    rel_pcb_angle    : relative angle of pcb w.r.t. baseplate    [unit : degree]
    """

    fig, ax = plt.subplots(figsize=(6,6.5), layout='constrained') ### Need at least matplotlib 3.5 version to use the plt.subplots(layout) 
    ax.set_box_aspect(1)
    #Lekai
    ax.set_title('Position2 Accuracy Plot', y=1.2, fontsize=20, fontdict={'weight': 'bold', 'size': 18, 'family': 'sans-serif'})

    marker_size = 8
    #################################
    #          Offset part          #
    #################################
    for entry in data:
        module_name = entry['module_name']
        rel_sensor_X = entry['rel_sensor_X'] * 1000
        rel_sensor_Y = entry['rel_sensor_Y'] * 1000

        rel_pcb_X = entry['rel_pcb_X'] * 1000
        rel_pcb_Y = entry['rel_pcb_Y'] * 1000

        ax.plot(rel_sensor_X, rel_sensor_Y, marker='o', markersize=marker_size, markerfacecolor='#F51AA4', markeredgecolor='#F26CA7', linestyle = 'None', label = 'Sensor wrt Baseplate' if entry == data[0] else None)
        ax.plot(rel_pcb_X,    rel_pcb_Y,    marker='o', markersize=marker_size, markerfacecolor='#2ca02c', markeredgecolor='#2ca02c', linestyle = 'None', label = 'Hexaboard wrt Baseplate' if entry == data[0] else None)
        # ax.plot(rel_sensor_X, rel_sensor_Y, marker='o', markersize=10, markerfacecolor='#F51AA4', markeredgecolor='#F26CA7', linestyle = 'None')
        # ax.plot(rel_pcb_X,    rel_pcb_Y,    marker='o', markersize=10, markerfacecolor='#2ca02c', markeredgecolor='#2ca02c', linestyle = 'None')
    
    #Lekai
    """
    broke_x = 84
    broke_y = 150
    ax.plot(broke_x, broke_y,    marker='o', markersize=marker_size, markerfacecolor='#2ca02c', markeredgecolor='#2ca02c', linestyle = 'None', label = None)
    ax.text(broke_x+2, broke_y+10, '(84, 486)', color='#2ca02c', fontsize=12)
    """
    ax.plot(np.array([0.]), np.array([0.]), marker='o', markersize=marker_size, markerfacecolor='k', markeredgecolor='k', linestyle = 'None', label = 'Baseplate')

    ax.set_xlabel(r'$\Delta x$ [$\mu m$]', fontsize=18)
    ax.set_ylabel(r'$\Delta y$ [$\mu m$]', fontsize=18)
    ax.xaxis.set_major_locator(MultipleLocator(100))
    ax.yaxis.set_major_locator(MultipleLocator(100))
    ax.xaxis.set_minor_locator(MultipleLocator(25))
    ax.yaxis.set_minor_locator(MultipleLocator(25))
    x_l, x_h = -250, 250
    y_l, y_h = -125, 375  
    ax.set_xlim(x_l, x_h)
    ax.set_ylim(y_l, y_h)
    ax.vlines(-50, -50, 50, colors='r')
    ax.vlines( 50, -50, 50, colors='r')
    ax.hlines(-50, -50, 50, colors='r')
    ax.hlines( 50, -50, 50, colors='r')
    ax.text(-50, 55, r'50 $\mu m$', color='r', fontsize=12)
    ax.vlines(-100, -100, 100, colors='b')
    ax.vlines( 100, -100, 100, colors='b')
    ax.hlines(-100, -100, 100, colors='b')
    ax.hlines( 100, -100, 100, colors='b')
    ax.text(-100, 105, r'100 $\mu m$', color='b', fontsize=12)
    # ax.vlines(0, y_l, y_h, colors='k')

    # ax.hlines(0, x_l, x_h, colors='k')

    plt.tick_params(axis='both', which='minor', direction='in', labelsize=0, length=5, width=1, right=True, top=True)
    plt.tick_params(axis='both', which='major', direction='in', labelsize=18, length=7, width=1.5, right=True, top=True)
    ax.legend(
        bbox_to_anchor=(0.1, 1.03, 1.0, 0.103),
        loc='lower right',
        ncol=2,
        borderaxespad=0.,
        frameon=False,
        prop={'weight': 'bold', 'size': 16, 'family': 'sans-serif'},
        handletextpad=0.,
        columnspacing=0
    )

    #################################
    #      Rotation angle part      #
    #################################
    # ax_sub = fig.add_axes([0.3, .53, .50, .26], polar=True) # high
    # ax_sub = fig.add_axes([0.3, .40, .50, .45], polar=True) # high
    ax_sub = fig.add_axes([0.3, .50, .50, .32], polar=True) # left / bottom / width / height

    # ax_sub = fig.add_axes([.40, .43, .52, .35], polar=True) # left, bottom, right, high

    # gauge_angle_max  = 0.4
    # gauge_angle_unit = 0.1
    # orig_gauge_angle_max  = 40
    # transfer_factor = 40. / gauge_angle_max
    # orig_gauge_angle_unit = transfer_factor * gauge_angle_unit

    gauge_angle_max  = 0.08
    gauge_angle_unit = 0.02
    orig_gauge_angle_max  = 40
    transfer_factor = 40. / gauge_angle_max
    orig_gauge_angle_unit = transfer_factor * gauge_angle_unit

    ax_sub.set_rmax(2)
    ax_sub.get_yaxis().set_visible(False)
    ax_sub.grid(False)

    ax_sub.set_theta_offset(np.pi/2)
    ax_sub.set_thetamin(-orig_gauge_angle_max)
    ax_sub.set_thetamax(orig_gauge_angle_max)
    ax_sub.set_rorigin(-2.5)

    tick = [ax_sub.get_rmax(),ax_sub.get_rmax()*0.97]
    for t  in np.deg2rad(np.arange(0,360,orig_gauge_angle_unit*0.5)):
        ax_sub.plot([t,t], tick, lw=0.72, color="k")

    tick = [ax_sub.get_rmax(),ax_sub.get_rmax()*0.9]
    for t  in np.deg2rad(np.arange(0,360,orig_gauge_angle_unit)):
        ax_sub.plot([t,t], tick, lw=0.72, color="k")

    ax_sub.set_thetagrids( np.arange(orig_gauge_angle_max, -orig_gauge_angle_max-orig_gauge_angle_unit, -orig_gauge_angle_unit), fontsize=9, fontweight='bold')
    ax_sub.set_xticklabels( np.round(np.arange(gauge_angle_max, -gauge_angle_max-gauge_angle_unit, -gauge_angle_unit), decimals=2),fontsize=9, fontweight='bold' )


    for entry in data:

        rel_sensor_angle = entry['rel_sensor_angle']
        rel_pcb_angle = entry['rel_pcb_angle']

        ax_sub.annotate('', xy        = (transfer_factor * rel_sensor_angle * np.pi / 180., 2),
                        xytext    = (0., -2.5),
                        arrowprops= dict(color    ='#F51AA4',
                                        arrowstyle="->",
                                        linewidth=2),
                    )
        ax_sub.annotate('', xy        = (transfer_factor * rel_pcb_angle * np.pi / 180., 1.6),
                        xytext    = (0., -2.5),
                        arrowprops= dict(color    ='#2ca02c',
                                        arrowstyle="->",
                                        linewidth=2),
                    )


    ax_sub.annotate('', xy        = (transfer_factor * 0. * np.pi / 180., 2),
                    xytext    = (0., -2.5),
                    arrowprops= dict(color    ='k',
                                     arrowstyle="->",
                                     linewidth=1
                                     ),
                )
    ax_sub.annotate('', xy        = (transfer_factor * 0.02 * np.pi / 180., 2),
                    xytext    = (transfer_factor * 0.02 * np.pi / 180., 0.),
                    arrowprops= dict(color    ='r',
                                     arrowstyle="-",
                                     linestyle ="dotted",
                                     linewidth=2
                                     ),
                )
    ax_sub.annotate('', xy        = (transfer_factor * -0.02 * np.pi / 180., 2),
                    xytext    = (transfer_factor * -0.02 * np.pi / 180., 0.),
                    arrowprops= dict(color    ='r',
                                     arrowstyle="-",
                                     linestyle ="dotted",
                                     linewidth=2
                                     ),
                )
    ax_sub.annotate('', xy        = (transfer_factor * 0.04 * np.pi / 180., 2),
                    xytext    = (transfer_factor * 0.04 * np.pi / 180., 0.),
                    arrowprops= dict(color    ='b',
                                     arrowstyle="-",
                                     linestyle ="dotted",
                                     linewidth=2
                                     ),
                )
    ax_sub.annotate('', xy        = (transfer_factor * -0.04 * np.pi / 180., 2),
                    xytext    = (transfer_factor * -0.04 * np.pi / 180., 0.),
                    arrowprops= dict(color    ='b',
                                     arrowstyle="-",
                                     linestyle ="dotted",
                                     linewidth=2
                                     ),
                )

    plt.savefig('Plots/Position2_5_productions_accuracy_plot.pdf')
    # plt.savefig(f'Plots/{module_name}_accuracy_plot.png')
    plt.close()


if __name__ == "__main__":


    """
    rel_sensor_X : relative X of sensor w.r.t. baseplate [unit : mm]
    rel_sensor_Y : relative Y of sensor w.r.t. baseplate [unit : mm]
    rel_pcb_X    : relative X of pcb w.r.t. baseplate    [unit : mm]
    rel_pcb_Y    : relative Y of pcb w.r.t. baseplate    [unit : mm]
    rel_sensor_angle : relative angle of sensor w.r.t. baseplate [unit : degree]
    rel_pcb_angle    : relative angle of pcb w.r.t. baseplate    [unit : degree]
    """


"""
data = [

    # December 10 pre-productions
    # P1 Left
    {
        'module_name' : '320MLF3W2IH0001',
        'rel_sensor_X' : 0.016,
        'rel_sensor_Y' : 0.054,
        'rel_sensor_angle' : 0.017,

        'rel_pcb_X' : 0.005,
        'rel_pcb_Y' : 0.096,
        'rel_pcb_angle' : 0.039
    },

    # P1 Right
    {
        'module_name' : 'ML_F3W2_IH_0002',
        'rel_sensor_X' : 0.005,
        'rel_sensor_Y' : 0.039,
        'rel_sensor_angle' : -0.005,

        'rel_pcb_X' : 0.023,
        'rel_pcb_Y' : 0.033,
        'rel_pcb_angle' : -0.004
    },

    # P2 Left
    {
        'module_name' : 'ML_F3W2_IH_0003',
        'rel_sensor_X' : 0.016,
        'rel_sensor_Y' : -0.043,
        'rel_sensor_angle' : -0.007,

        'rel_pcb_X' : -0.041,
        'rel_pcb_Y' : -0.035,
        'rel_pcb_angle' : 0.016
    },
    
    # P2 Right
    {
        'module_name' : 'ML_F3W2_IH_0004',
        'rel_sensor_X' : -0.023,
        'rel_sensor_Y' : -0.035,
        'rel_sensor_angle' : -0.011,

        'rel_pcb_X' : -0.009,
        'rel_pcb_Y' : -0.066,
        'rel_pcb_angle' : -0.017
    },  

    # P3 Left
    {
        'module_name' : 'ML_F3W2_IH_0005',
        'rel_sensor_X' : 0.020,
        'rel_sensor_Y' : 0.024,
        'rel_sensor_angle' : 0.019,

        'rel_pcb_X' : -0.031,
        'rel_pcb_Y' : 0.011,
        'rel_pcb_angle' : 0.059
    },    

    # P3 Right
    {
        'module_name' : 'ML_F3W2_IH_0006',
        'rel_sensor_X' : -0.007,
        'rel_sensor_Y' : 0.024,
        'rel_sensor_angle' : -0.011,

        'rel_pcb_X' : 0.031,
        'rel_pcb_Y' : 0.046,
        'rel_pcb_angle' : -0.011
    },

    # P4 Left
    {
        'module_name' : 'ML_F3W2_IH_0007',
        'rel_sensor_X' : -0.002,
        'rel_sensor_Y' : 0.021,
        'rel_sensor_angle' : 0.026,

        'rel_pcb_X' : -0.050,
        'rel_pcb_Y' : 0.045,
        'rel_pcb_angle' : 0.017
    },    

    # P4 Right
    {
        'module_name' : 'ML_F3W2_IH_0008',
        'rel_sensor_X' : -0.020,
        'rel_sensor_Y' : 0.031,
        'rel_sensor_angle' : -0.005,

        'rel_pcb_X' : 0.011,
        'rel_pcb_Y' : 0.024,
        'rel_pcb_angle' : -0.004
    },

    # P5 Left
    {
        'module_name' : 'ML_F3W2_IH_0009',
        'rel_sensor_X' : 0.020,
        'rel_sensor_Y' : 0.021,
        'rel_sensor_angle' : 0.025,

        'rel_pcb_X' : -0.028,
        'rel_pcb_Y' : -0.003,
        'rel_pcb_angle' : 0.047
    },    

    # P5 Right
    {
        'module_name' : 'ML_F3W2_IH_0010',
        'rel_sensor_X' : -0.015,
        'rel_sensor_Y' : 0.014,
        'rel_sensor_angle' : -0.008,

        'rel_pcb_X' : 0.014,
        'rel_pcb_Y' : 0.011,
        'rel_pcb_angle' : -0.028
    },
]
"""

"""
data = [

    # 5 pre-productions, Position1
    # P1 Left
    {
        'module_name' : 'ML_F3W2_IH_0001',
        'rel_sensor_X' : 0.016,
        'rel_sensor_Y' : 0.054,
        'rel_sensor_angle' : 0.017,

        'rel_pcb_X' : 0.005,
        'rel_pcb_Y' : 0.096,
        'rel_pcb_angle' : 0.039
    },

    
    # P2 Left
    {
        'module_name' : 'ML_F3W2_IH_0003',
        'rel_sensor_X' : 0.016,
        'rel_sensor_Y' : -0.043,
        'rel_sensor_angle' : -0.007,

        'rel_pcb_X' : -0.041,
        'rel_pcb_Y' : -0.035,
        'rel_pcb_angle' : 0.016
    },

    # P3 Left
    {
        'module_name' : 'ML_F3W2_IH_0005',
        'rel_sensor_X' : 0.020,
        'rel_sensor_Y' : 0.024,
        'rel_sensor_angle' : 0.019,

        'rel_pcb_X' : -0.031,
        'rel_pcb_Y' : 0.011,
        'rel_pcb_angle' : 0.059
    },    

    # P4 Left
    {
        'module_name' : 'ML_F3W2_IH_0007',
        'rel_sensor_X' : -0.002,
        'rel_sensor_Y' : 0.021,
        'rel_sensor_angle' : 0.026,

        'rel_pcb_X' : -0.050,
        'rel_pcb_Y' : 0.045,
        'rel_pcb_angle' : 0.017
    },    

    # P5 Left
    {
        'module_name' : 'ML_F3W2_IH_0009',
        'rel_sensor_X' : 0.020,
        'rel_sensor_Y' : 0.021,
        'rel_sensor_angle' : 0.025,

        'rel_pcb_X' : -0.028,
        'rel_pcb_Y' : -0.003,
        'rel_pcb_angle' : 0.047
    },    
]
"""


data = [

    # 5 pre-productions, Position2
    # P1 Right
    {
        'module_name' : 'ML_F3W2_IH_0002',
        'rel_sensor_X' : 0.005,
        'rel_sensor_Y' : 0.039,
        'rel_sensor_angle' : -0.005,

        'rel_pcb_X' : 0.023,
        'rel_pcb_Y' : 0.033,
        'rel_pcb_angle' : -0.004
    },

    # P2 Right
    {
        'module_name' : 'ML_F3W2_IH_0004',
        'rel_sensor_X' : -0.023,
        'rel_sensor_Y' : -0.035,
        'rel_sensor_angle' : -0.011,

        'rel_pcb_X' : -0.009,
        'rel_pcb_Y' : -0.066,
        'rel_pcb_angle' : -0.017
    },  

    # P3 Right
    {
        'module_name' : 'ML_F3W2_IH_0006',
        'rel_sensor_X' : -0.007,
        'rel_sensor_Y' : 0.024,
        'rel_sensor_angle' : -0.011,

        'rel_pcb_X' : 0.031,
        'rel_pcb_Y' : 0.046,
        'rel_pcb_angle' : -0.011
    },

    # P4 Right
    {
        'module_name' : 'ML_F3W2_IH_0008',
        'rel_sensor_X' : -0.020,
        'rel_sensor_Y' : 0.031,
        'rel_sensor_angle' : -0.005,

        'rel_pcb_X' : 0.011,
        'rel_pcb_Y' : 0.024,
        'rel_pcb_angle' : -0.004
    },

    # P5 Right
    {
        'module_name' : 'ML_F3W2_IH_0010',
        'rel_sensor_X' : -0.015,
        'rel_sensor_Y' : 0.014,
        'rel_sensor_angle' : -0.008,

        'rel_pcb_X' : 0.014,
        'rel_pcb_Y' : 0.011,
        'rel_pcb_angle' : -0.028
    },
]


make_accuracy_plot(data)
