// F04_MACHINA — configuration Remotion.
const { Config } = require('@remotion/cli/config');

Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
Config.setConcurrency(1); // 1 worker : coût maîtrisé (au lieu des 10 de l'ancien OMNIS)
Config.setChromiumOpenGlOption('--use-gl=angle --use-angle=swiftshader');
