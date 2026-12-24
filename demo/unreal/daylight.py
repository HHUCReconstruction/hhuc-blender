"""Daytime metering in survey metres, shared by both UE maps.

The boxes follow occupied floor areas, independent of camera paths and FOV.
Leave a blend margin inside glazed walls and across the library vestibule.
"""

from math import atan2, degrees

FOG_DENSITY = .0018
FOG_START_CM = 11300.
SKY_TINT = (1., .918, .77)
OUTDOOR = dict(
    auto_exposure_min_brightness=11.35, auto_exposure_max_brightness=15.,
    auto_exposure_low_percent=18., auto_exposure_high_percent=92.,
    auto_exposure_speed_up=20., auto_exposure_speed_down=4.5,
    auto_exposure_bias=.02, bloom_intensity=.055, film_toe=.42,
    local_exposure_highlight_contrast_scale=.70,
    local_exposure_shadow_contrast_scale=.45,
)


def interior(min_ev):
    return dict(auto_exposure_min_brightness=min_ev, auto_exposure_low_percent=16.,
                auto_exposure_bias=0., film_toe=.51, local_exposure_highlight_contrast_scale=.78,
                local_exposure_shadow_contrast_scale=.69)


# label, (x0,x1,y0,y1,z0,z1), blend distance, minimum EV100, rotation about Z
LIBRARY = (
    ('西阅览楼', (-17.4,21.8,89.9,98.4,.7,17.3), 1.5, 5., 0),
    ('东刊阅室', (44.3,53.,101.9,111.6,.7,10.2), 1.45, 5., 0),
    ('中庭与楼梯', (23.3,34.2,91.9,105.7,.7,6.3), 2., 9.6, 0),
    ('中庭东回廊', (34.,43.4,98.3,105.7,.7,6.3), 2.1, 9.6, 0),
)
CAMPUS = (
    ('学生活动中心礼堂', (-34.7,2.1,128.4,148.8,1.4,10.), 1.55, 4.2, 0),
    ('海苑餐厅', (325.4,357.4,198.7,212.,.6,13.), 1.8, 5., 0),
    ('海苑弧窗', (332.4,350.4,194.9,199.,.6,13.), 1.8, 5., 0),
    ('寝室与走道样板', (207.,223.,157.,179.,-15.,-12.), 1., 4.2, 0),
    ('厚德楼门厅', (352.1,364.9,17.7,29.6,.6,8.), 1.8, 7., 0),
    ('厚德楼东梯', (408.,413.,21.4,28.,.2,16.), 1.3, 9.5, 0),
    ('为学楼门厅', (31.8,50.3,29.7,35.8,.65,4.3), 1.5, 7., -degrees(atan2(98,167))),
    ('商学院北门厅', (-25.,-15.,32.8,39.,.6,4.), 1.3, 7., 0),
    ('英才楼西门厅', (80.3,94.7,-19.8,-6.1,.55,3.3), 1.4, 8., 0),
    ('工程训练中心门厅', (181.6,188.9,17.6,24.5,.55,4.3), 1.35, 7., 0),
    ('文体馆门厅', (-193.,-173.,1.3,8.9,6.35,13.), 1.6, 7., 0),
)


def rooms(campus):
    return LIBRARY + CAMPUS if campus else LIBRARY
