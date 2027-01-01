"""UE dry fountain. UV1 is authored in areas/ruoshui/photo/jet_flow.py.

All stages use a shared 42 second clock. Units are metres except for
Unreal's vertex displacement. No textures, per-frame seeds or emitters.
"""

_CLOCK = """
float cycle = frac(Seconds/42.);
float w = 6.283185307*cycle;
"""

# Each of the six corners of a drop has the same UV1. Reserve part of
# that population for short secondary flights without extra draw calls.
_FLIGHT = """
float id = round(Nozzle.x);
bool side = id >= 5;
float v = abs(Nozzle.y-.5);
bool bead = v > 1.5;
float seed = frac((v-2)*23.73+id*.618034);
bool bounce = bead && seed < .29;
float laps = bounce ? (side ? 107. : 92.) : (side ? 30. : 21.);
float u = bead ? frac(v-2+cycle*laps) : saturate(v);
float age = bounce ? 1.+u*(side ? 30. : 21.)/laps : u;
float lane = side ? fmod(id-5,65)-32 : id-2;
float groupId = side ? floor(abs(lane)/9) : abs(lane);
float phase = (id-5)*2.39996;
float t = fmod(cycle*42+33-age*(side ? 1.4 : 2.),42.);
"""

# Same envelopes as rs_score in photo/jet_cycle.py. t is launch time.
_SCORE = """
float delay = .23*groupId;
float fan = smoothstep(13.4,15.5,t)-smoothstep(18.1,20.8,t);
float haze = smoothstep(18.2,20.4,t)-smoothstep(23.4,25.3,t);
float crest = smoothstep(28+delay,31+delay,t)-smoothstep(36-delay,40,t);
float pulse = smoothstep(0,2+delay,t)-smoothstep(3.2,6.5,t)
            + smoothstep(6.6,8.7+delay,t)-smoothstep(10,13.4,t);
float rise = smoothstep(24+delay,27+delay,t)-smoothstep(35-delay,39.8,t);
float sideH = .034+.39*fan+.165*haze+.96*crest;
float sideR = .055+.56*fan+.87*haze+.94*crest;
float highH = .122+(.78-.058*groupId)*pulse+.115*fan-.067*haze
            +(.825-.052*groupId+.046*cos(3*t+groupId))*rise;
float highR = .42+.5*pulse+.56*rise+1.12*fan+.83*haze;
"""

MOTION = _CLOCK + """
// Extend the existing volume from its fixed bottom to the spray tips.
if (Nozzle.x > 134.5) return float3(0,0,max(0.,Coord.z-5.2)*(6.10/1.704-1.));
""" + _FLIGHT + _SCORE + """
float offset = side ? (id < 70 ? -2.85 : 2.85) : 0;
float3 pivot = float3(120.14-offset, -63-lane*(side ? .245 : 2.04), .047);
float3 rest = Coord.xyz-100*pivot;
float height = side ? sideH : highH;
float reach = side ? sideR : highR;
float gust = sin(5*w+lane*.14)+.38*cos(9*w-.11*lane);
float travel = phase + 6.283185307*(age-cycle*(side ? 30. : 21.));
float scatter = side ? saturate((.56*fan+.87*haze)*1.66) : 0;
float3 plume = scatter*saturate(rest.z/246.)*float3(34*cos(phase),-54*sin(phase),26.5*sin(3*phase));
float3 moving = rest*float3(reach,reach,height)+plume;
moving.z *= 1.+(side ? .029 : .027)*sin(travel);
float2 drift = height*float2(10.*gust,14.*gust-16.);
if (bounce) {
    float az = 6.283185307*frac(91.17*v+id*.384);
    float2 skip = float2(cos(az),sin(az))*(9.+94.*seed);
    float2 hit = moving.xy+drift+skip*u;
    float z = (side ? .043 : .026)*rest.z*(.48+4.8*seed)*saturate(.22+height)*4.*u*(1.-u);
    // The neutral bead is several metres above the ground. Shortening
    // its trajectory also flattens its mesh, so restore the tip thickness.
    return float3(hit,z+1.3)+Hull.xyz*float3(.28,.28,1.06)-rest;
}
if (bead) {
    moving *= float3(u,u,4.*u*(1.-u));
    // Keep separated side drops readable after perspective minification.
    if (side) moving += Hull.xyz*float3(.35,.35,.48)*smoothstep(.16,.52,u);
}
moving.xy += drift*u*u;
// Wave displacement goes to zero at both ends.
float a = travel*2.+u*2.3;
float r = sin(3.14159265*u);
moving += r*r*height*(side ? .94 : 2.1)*float3(cos(a),sin(a),.54*sin(a+.76));
return moving-rest;
"""

OPTICS = _CLOCK + """
// Return optical coverage and local lamp attenuation separately.
if (Nozzle.x < 134.5) {
""" + _FLIGHT + """
    float fogMix = smoothstep(18.1,20.5,t)-smoothstep(23.4,25.5,t);
    float fanMix = smoothstep(13.4,15.5,t)-smoothstep(18.1,20.8,t);
    float gain = .46+1.44*exp(-max(0.,Pos.z-5.)*.0095);
    if (bead) {
        float glint = .5+.5*sin(phase+seed*67.+6.283185307*u);
        float gate = smoothstep(0.,.11,u)*(1.-smoothstep(.88,1.,u));
        return float2(saturate(Density*gate*(.93+1.19*glint)*(1.-.42*fogMix)),gain*(.85+1.37*glint));
    }
    // Advect breakup at the same speed as the detached beads.
    float a = 6.283185307*(u-cycle*(side ? 30. : 21.));
    float lobe = sin(5.*a+phase)+.62*sin(9.*a-phase*2.)+.36*cos(13.*a+phase*.7);
    float split = smoothstep(-.36,1.35,lobe);
    float rim = smoothstep(.54,.94,u);
    float atomise = smoothstep(.06,side ? .38 : .29,u);
    float core = lerp(.34+.36*split,.009+.45*split*split,atomise);
    core *= (1.-.77*rim)*(1.-.81*fogMix-.26*fanMix);
    return float2(Density*core,gain*(.76+.34*split));
}
// Integrate from the entry face or the eye inside the volume.
float3 center = float3(120.14,-63.,3.102);
float3 edge = float3(3.85,8.82,3.05);
float3 eye = Eye.xyz*.01-center;
bool within = all(abs(eye)<edge);
if (within == (Facing>0)) return float2(0,0);
float3 p = within ? eye : Pos.xyz*.01-center;
float3 ray = -normalize(ToEye.xyz);
float3 safeRay = sign(ray)*max(abs(ray),.0001)+.000001;
float3 farHit = (sign(safeRay)*edge-p)/safeRay;
float span = clamp(min(farHit.x,min(farHit.y,farHit.z)),0.,21.);
float optical = 0.;
float light = 0.;
float groupId = 0.;
float t = fmod(cycle*42+32.,42.);
""" + _SCORE + """
float wind = sin(5.*w)+.38*cos(9.*w);
float fog = .39*fan+.92*haze;
float landing = 2.85-2.508*sideR;
float stepSize = span/36.;
[loop] for (int i=0;i<36;i++) {
    float3 q = p + ray*(stepSize*(i+.5));
    q.z += 3.05;
    float2 fade = 1.-smoothstep(float2(2.94,7.65),float2(3.79,8.74),abs(q.xy));
    float n = .23*sin(5.7*q.y+3.8*q.z+sin(4.*q.x+5.*w)-12.*w)
             +.17*cos(7.2*q.x-4.*q.y+5.9*q.z-17.*w)
             +.11*sin(14.1*q.y-8.2*q.x+10.3*q.z-28.*w);
    // Soft falling spray around the five heads. Outer heads are lower.
    float2 r = q.xy - float2(.045*wind,.055*wind-.067)*q.z;
    float k = clamp(round(r.y/2.04),-2.,2.);
    r.y -= 2.04*k;
    float top = max(.3,5.28*highH-abs(k)*(.31*pulse+.27*rise));
    float h = q.z/top;
    float radius = .24+.44*saturate(h)+.18*fan;
    float grain = sin(23.*q.y+7.*q.x+17.*w+3.*sin(q.z*3.-w*9.))
                + .61*cos(28.*q.x-17.*q.y+15.*q.z-26.*w);
    float cone = saturate(1.-dot(r,r)/(radius*radius)+.42*n+.10*grain);
    cone *= (1.-smoothstep(.68,1.06,h+.096*n))*smoothstep(.005,.18,h);
    float cloud = cone*cone*(.15+.12*saturate(h))*(.33+.84*highH);
    // The side streams shed spray near the turning point. Follow the
    // ballistic envelope, letting spray spread out on the falling side.
    float f = saturate((2.85-abs(q.x))/(2.508*sideR));
    float curve = 4.*f*(1.-f)*sideH*(2.43+.09*cos(.78*q.y));
    float along = saturate((f-.24)*5.)*(1.-smoothstep(.64,1.,f));
    float fringe = saturate(1.-abs(q.z-curve+.14+.15*n)/(.18+.55*f)+.50*n+.14*grain);
    cloud += .025*sideH*along*fringe*fringe;
    // Near-ground splash and the timed fog bank have different lifetimes.
    float dd = abs(abs(q.x)-landing);
    float strip = saturate(.61-dd*1.96-q.z*2.78+.94*n+.20*grain);
    float toe = saturate(.91-1.96*dot(r,r)-1.92*q.z+.71*n+.15*grain);
    float splash = strip*strip*sideH*.94+toe*toe*highH*.95;
    float bank = max(0.,fog*(.67+n)-.68*q.z-.049*q.x*q.x);
    float dens = (cloud*(1.+n+.17*grain)+splash+.72*bank*bank)*fade.x*fade.y;
    optical += dens;
    light += dens*(.76+1.04/(1.+2.1*q.z));
}
return float2(1.-exp(-optical*stepSize),light/max(.0001,optical));
"""


# Wet stone persists between changes. Wavelets move out from where jets
# hit the paving, one flight time behind the change in nozzle pressure.
PAVING = _CLOCK + """
float2 p = SitePos.xy*.01-float2(120.14,-63.);
float2 d = abs(p);
if (d.x>4.5 || d.y>10.) return float4(0,0,0,0);
float groupId = min(3.,floor(d.y/2.205));
float t = fmod(cycle*42+31.6,42.);
""" + _SCORE + """
float m = .39*(Mottle-.5)+.092*sin(3.3*p.y+4.1*p.x)+.052*cos(8.*p.x-3.5*p.y);
float2 band = 1.-smoothstep(float2(2.62,7.94),float2(3.74,9.23),d+m);
float wet = band.x*band.y*(.94+.06*Mottle);
float x = d.x-(2.85-2.508*sideR);
float y = p.y-clamp(round(p.y/2.04),-2.,2.)*2.04;
float2 off = float2(p.x,y);
float dist = length(off);
float radial = highH*(1.-smoothstep(.25,1.45,dist));
float row = sideH*(1.-smoothstep(.12,.75,abs(x)));
float2 ripple = radial*off/max(.01,dist)*sin(57.*dist-82.*w)
              + row*float2(sin(63.*x)*cos(86.*w+sin(7.*y)),.45*cos(44.*y-55.*w));
ripple += .29*float2(sin(42.*p.y+34.*p.x-51.*w),cos(31.*p.y-37.*p.x+37.*w));
// Only the lit variant receives warm spill. Break the narrow reflections
// at the wet grout and ripple troughs, keeping the perimeter unlit.
float lane = p.y-clamp(round(p.y/.245),-32.,32.)*.245;
float source = length(float2(d.x-2.85,lane*2.7));
float spill = sideH*exp(-2.9*source)+.74*radial+.35*row;
return float4(wet,ripple*.058,wet*spill*saturate(.42+.35*ripple.x+.27*ripple.y));
"""
