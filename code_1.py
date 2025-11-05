# import OpenSMOG
from OpenSMOG import SBM

#Choose some basic runtime settings.  We will call our system 8cgn_8ccs
SMOGrun = SBM(name='8cgn_8ccsNew', time_step=0.002, collision_rate=1.0, r_cutoff=0.65, temperature=0.5)

#Select a platform and GPU IDs (if needed)
#We will use opencl.  If you want to perform CPU-only calculations, set platform to 'CPU'.
SMOGrun.setup_openmm(platform='opencl',GPUindex='default')

#Decide where to save your data (here, output8cgn_8ccs1)
SMOGrun.saveFolder('output8cgn_8ccsNew')

#You may optionally set some input file names to variables
SMOG_grofile = '8cgn_noChainN.OpenSMOG.AA.gro'
SMOG_topfile = '8ccs_noChainN.OpenSMOG.AA.top'
SMOG_xmlfile = '8ccs_noChainN.OpenSMOG.AA.xml'

#Load your force field data
SMOGrun.loadSystem(Grofile=SMOG_grofile, Topfile=SMOG_topfile, Xmlfile=SMOG_xmlfile)

#Create the context, and prepare the simulation to run
SMOGrun.createSimulation()

