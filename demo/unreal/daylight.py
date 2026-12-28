"""Daytime metering in survey metres, shared by both UE maps.

The boxes follow occupied floor areas, independent of camera paths and FOV.
Leave a blend margin inside glazed walls and across the library vestibule.
"""

from math import atan2, degrees

FOG_DENSITY = .00315
FOG_START_CM = 4900.
SKY_TINT = (1., .958, .897)
OUTDOOR = dict(
    auto_exposure_min_brightness=11.35, auto_exposure_max_brightness=15.,
    auto_exposure_low_percent=18., auto_exposure_high_percent=92.,
    auto_exposure_speed_up=20., auto_exposure_speed_down=4.5,
    auto_exposure_bias=.02, bloom_intensity=.055, film_toe=.42,
    local_exposure_highlight_contrast_scale=.70,
    local_exposure_shadow_contrast_scale=.59,
)


def interior(min_ev,name=''):
    # The covered walkway is open at both ends. Protect the exterior highlights
    # while allowing the shaded panels and lettering to lift above the toe.
    if name=='水文化长廊膜下':
        return dict(auto_exposure_min_brightness=min_ev,auto_exposure_low_percent=16.,
                    auto_exposure_high_percent=85.,auto_exposure_bias=.13,film_toe=.45,
                    local_exposure_highlight_contrast_scale=.54,
                    local_exposure_shadow_contrast_scale=.54)
    # Meter the covered ground floor separately from the upper glass lobby.
    # Exclude the small sunlit exits when exposing for the doors and tile.
    if name in ('文体馆架空横廊','文体馆一层门厅','文体馆西廊口','文体馆东廊口',
                '文体馆一楼西侧廊','文体馆一楼东侧廊'):
        return dict(auto_exposure_min_brightness=min_ev,auto_exposure_low_percent=12.,
                    auto_exposure_high_percent=80.,auto_exposure_bias=.32,film_toe=.43,
                    local_exposure_highlight_contrast_scale=.52,
                    local_exposure_shadow_contrast_scale=.48)
    # The undercroft hall has no direct daylight. Keep the projection
    # surface white without losing the green stage panels and dark ceiling.
    if name=='文体馆一楼多功能厅':
        return dict(auto_exposure_min_brightness=min_ev,auto_exposure_max_brightness=9.45,
                    auto_exposure_low_percent=16.,auto_exposure_high_percent=84.,
                    auto_exposure_bias=.12,film_toe=.43,
                    local_exposure_highlight_contrast_scale=.65,
                    local_exposure_shadow_contrast_scale=.57)
    # The double-height court has end glazing and deep, shaded stands.
    # Meter the seating and maple floor independently of the glass lobby.
    if name=='文体馆二层球场':
        return dict(auto_exposure_min_brightness=min_ev,auto_exposure_max_brightness=11.65,
                    auto_exposure_low_percent=15.,auto_exposure_high_percent=84.,
                    auto_exposure_bias=.16,film_toe=.43,
                    local_exposure_highlight_contrast_scale=.59,
                    local_exposure_shadow_contrast_scale=.53)
    # Meter the bottom of the ten-storey light well independently of the
    # entrance doors. A small patch of visible sky otherwise hides the soffits.
    if name=='卓越楼天井底部':
        return dict(auto_exposure_min_brightness=min_ev,auto_exposure_max_brightness=8.85,
                    auto_exposure_low_percent=12.,auto_exposure_high_percent=72.,
                    auto_exposure_bias=.46,film_toe=.42,
                    local_exposure_highlight_contrast_scale=.54,
                    local_exposure_shadow_contrast_scale=.40)
    if name=='卓越楼天井回廊':
        return dict(auto_exposure_min_brightness=min_ev,auto_exposure_low_percent=16.,
                    auto_exposure_bias=.19,film_toe=.475,
                    local_exposure_highlight_contrast_scale=.68,
                    local_exposure_shadow_contrast_scale=.56)
    # Expose for the shaded desks between blue screens and retain the window detail.
    desks=name in ('英才二层科协工作室','英才二层工作室北窗','英才二层大创基地','英才二层科协与215门前')
    # The elevator recess and entrance are shaded by the cross-beams.
    # Protect the bright court windows without dropping the side signs into shadow.
    hall=name in ('英才二层电梯厅','英才二层电梯厅西廊')
    return dict(auto_exposure_min_brightness=min_ev, auto_exposure_low_percent=16.,
                auto_exposure_bias=.72 if hall else .41 if desks else 0., film_toe=.46 if hall else .51,
                local_exposure_highlight_contrast_scale=.65 if hall else .70 if desks else .78,
                local_exposure_shadow_contrast_scale=.49 if hall else .57 if desks else .69)


# label, (x0,x1,y0,y1,z0,z1), blend distance, minimum EV100, rotation about Z
LIBRARY = (
    ('西阅览楼', (-17.4,21.8,89.9,98.4,.7,17.3), 1.5, 5., 0),
    ('东刊阅室', (44.3,53.,101.9,111.6,.7,10.2), 1.45, 5., 0),
    ('中庭与楼梯', (23.3,34.2,91.9,105.7,.7,6.3), 2., 9.6, 0),
    ('中庭东回廊', (34.,43.4,98.3,105.7,.7,6.3), 2.1, 9.6, 0),
)
CAMPUS = (
    ('水文化长廊膜下', (-37.35,1.93,153.28,162.75,.38,7.12), 1.68, 9.45, 0),
    ('学生活动中心礼堂', (-34.7,2.32,128.4,148.8,1.4,10.), 1.55, 4.2, 0),
    ('学生活动中心门厅', (2.32,9.31,128.4,148.8,1.43,5.82), .77, 5.65, 0),
    ('河苑南厅', (8.96,45.53,183.48,196.5,.66,8.73), 1.1, 5.48, 0),
    ('河苑东厅', (41.4,54.31,192.55,217.46,.66,8.73), 1.1, 5.48, 0),
    ('河苑二楼卡座', (41.4,54.31,217.45,222.53,5.12,8.73), .95, 5.48, 0),
    ('河苑斜门厅', (45.5,51.55,189.34,192.65,.66,8.73), .8, 5.56, 0),
    ('海苑西梯厅', (310.76,318.18,197.02,212.63,.6,13.64), 1., 5.18, 0),
    ('海苑西梯过道', (318.,325.45,201.72,212.65,.6,13.64), 1., 5.18, 0),
    ('海苑东梯厅', (364.11,368.06,202.69,212.6,.6,13.64), 1., 5.18, 0),
    ('海苑东连廊', (357.35,364.25,202.61,212.63,4.97,13.64), 1., 5.18, 0),
    ('海苑餐厅', (325.4,357.4,198.7,212.,.6,13.), 1.8, 5., 0),
    ('海苑弧窗', (332.4,350.4,194.68,199.,.6,13.), 1.8, 5., 0),
    ('寝室与走道样板', (207.,223.,157.,179.,-15.,-12.), 1., 4.2, 0),
    ('卓越楼门厅及内廊', (354.9,407.1,-56.1,-40.76,.53,4.08), 1.23, 5.72, 0),
    ('卓越楼天井回廊', (354.9,407.1,-56.1,-45.6,4.08,42.41), 1.1, 6.18, 0),
    ('卓越楼天井底部', (376.02,385.98,-53.13,-48.99,.57,3.82), 1.23, 5.25, 0),
    ('厚德楼门厅', (352.1,364.9,17.7,30.19,.6,8.), 1.25, 6.48, 0),
    ('厚德楼主楼', (365.82,396.6,8.77,30.91,.6,20.48), .78, 6.17, 0),
    ('厚德楼东翼', (396.97,416.36,8.77,25.68,.6,16.29), .84, 6.21, 0),
    ('厚德楼西翼', (329.9,365.56,8.77,22.55,.6,16.24), .82, 6.16, 0),
    ('厚德楼西连廊', (344.77,351.13,22.56,24.91,.6,8.11), .43, 5.95, 0),
    ('厚德楼椭圆附楼', (328.31,351.87,25.97,41.27,.57,8.93), .86, 5.48, -40.107),
    ('厚德楼东梯', (408.,413.,21.4,28.,.2,16.), 1.3, 9.5, 0),
    ('英才西门厅', (78.44,94.27,-19.66,-6.16,.54,3.28), .96, 7.8, 0),
    ('英才西门转角', (90.22,96.48,-5.56,-.83,.54,3.31), .67, 6.42, 0),
    ('英才北翼内廊', (96.12,169.87,-3.46,-.89,.54,22.29), .79, 5.74, 0),
    ('英才北翼西梯', (100.17,107.24,-9.59,-3.36,.54,22.29), .66, 6.67, 0),
    ('英才二层科协前厅与EC', (94.48,111.32,-.93,1.93,4.35,7.74), .36, 5.58, 0),
    ('英才二层EC入口', (94.50,111.32,1.93,5.22,4.35,7.74), .36, 5.58, 0),
    ('英才二层科协前厅西段', (89.26,94.48,-.93,1.93,4.35,7.74), .36, 5.58, 0),
    # 215 ends at the west face of the square (95.85 - 6.22 m).
    # The lifted return opposite the west stairs starts at 95.85 + 4.24 m.
    ('英才二层大创基地', (79.57,89.63,-9.51,-.92,4.35,7.74), .32, 6.04, 0),
    ('英才二层科协与215门前', (89.63,95.51,-6.33,-.91,4.35,7.74), .55, 5.78, 0),
    ('英才二层南向窗廊', (93.60,95.55,-48.43,-6.30,4.35,7.74), .54, 6.05, 0),
    ('英才二层南楼横廊', (93.55,144.75,-50.86,-48.34,4.35,7.74), .81, 5.67, 0),
    ('英才二层天井连桥', (141.79,144.87,-48.43,-9.79,4.35,7.74), .74, 6.56, 0),
    ('英才二层北梯过厅', (142.06,144.59,-9.86,-3.31,4.35,7.74), .78, 5.91, 0),
    ('英才二层电梯厅西廊', (95.51,100.09,-3.52,-.91,4.35,7.74), .76, 5.48, 0),
    ('英才二层电梯厅', (100.09,110.14,-4.32,-.91,4.35,7.74), .54, 5.22, 0),
    ('英才二层科协工作室', (78.24,89.26,-.91,5.02,4.35,7.74), .34, 6.12, 0),
    ('英才二层工作室北窗', (78.24,89.26,5.02,10.79,4.35,7.74), .34, 6.12, 0),
    ('英才科协窗前', (89.26,94.50,1.93,10.79,4.35,7.74), .42, 6.2, 0),
    ('英才二层咖啡屋与窗廊', (94.50,108.63,5.22,10.79,4.35,7.74), .39, 5.84, 0),
    ('英才北侧圆梯', (142.57,146.32,-1.,5.68,.54,22.29), .83, 6.19, 0),
    ('英才北门斗', (136.78,140.47,-.22,4.38,.53,3.12), .67, 8.1, 0),
    ('为学北楼室内', (-60.4,7.74,11.62,17.46,.41,17.02), .83, 6.1, 0),
    ('为学北楼内廊', (-20.99,7.68,9.55,11.7,.41,17.02), .84, 6.7, 0),
    ('为学南楼室内', (-10.6,57.47,-18.37,-12.28,.41,17.01), .77, 6.1, 0),
    ('为学东南内廊', (28.9,57.42,-20.6,-18.34,.41,17.), .85, 6.8, 0),
    ('为学东院过道', (8.03,51.,15.23,22.76,.41,7.47), .92, 6.2, 0),
    ('为学西南过道', (-53.78,-10.84,-25.38,-17.16,.41,7.09), .83, 6., 0),
    ('为学南院过道', (-61.56,17.75,-42.37,-36.44,.41,7.14), .85, 6., 0),
    ('为学北院过道', (-14.9,33.61,32.24,39.72,.41,7.4), .95, 6.35, 0),
    ('商院楼梯平台', (-25.1,-17.3,27.71,32.72,.45,7.35), .8, 6.6, 0),
    ('为学楼门厅', (31.8,50.3,29.7,35.8,.65,4.3), 1.5, 7., -degrees(atan2(98,167))),
    ('为学后门厅', (17.9,22.5,-42.1,-35.65,.49,3.65), 1.15, 7.7, 0),
    ('商学院北门厅', (-25.,-15.,32.8,39.,.6,4.), 1.3, 7., 0),
    ('工程训练中心门厅', (180.94,189.13,17.41,24.69,.55,4.26), .85, 6.45, 0),
    ('工训中央楼梯与上层教室', (180.99,189.1,-7.22,41.46,4.27,11.95), .85, 6.65, 0),
    ('工训西窗挑廊', (176.96,180.98,14.02,28.08,4.43,8.06), .63, 7.25, 0),
    ('工训三层转角窗', (178.29,180.98,14.81,27.29,8.31,11.65), .68, 7.65, 0),
    # Side approaches are under the broad upper truss only. Let the eye
    # adapt progressively before entering the shorter, lower ceiling.
    ('文体馆西廊口', (-200.49,-194.46,10.23,15.77,.38,3.91), 1.65, 8.40, 0),
    ('文体馆东廊口', (-171.64,-165.61,10.23,15.77,.38,3.91), 1.65, 8.40, 0),
    ('文体馆架空横廊', (-194.46,-171.64,9.74,16.04,.35,3.96), 1.85, 6.80, 0),
    ('文体馆一层门厅', (-189.16,-176.94,1.79,9.74,.68,3.94), 1.12, 6.13, 0),
    ('文体馆门厅', (-193.,-173.,1.3,8.9,6.35,13.), 1.6, 7., 0),
    # Return from the lobby down both enclosed side passages. Stop at
    # the rear door line, where the hall takes over from the west passage.
    ('文体馆一楼西侧廊', (-199.79,-189.16,1.61,4.98,.67,3.91), .82, 6.10, 0),
    ('文体馆一楼东侧廊', (-176.94,-166.31,1.61,4.98,.67,3.91), .82, 6.10, 0),
    ('文体馆一楼多功能厅', (-199.90,-184.04,-14.66,1.61,.69,4.63), .87, 5.76, 0),
    ('文体馆二层球场', (-200.68,-165.42,-38.67,.11,6.69,16.18), 1.08, 8.85, 0),
)


def rooms(campus):
    return LIBRARY + CAMPUS if campus else LIBRARY
