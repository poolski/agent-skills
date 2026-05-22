import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const skillsDir = path.resolve(__dirname, '../../skills');

export const AgentSkillsPlugin = async ({ config }) => {
  config({
    skills: {
      paths: [skillsDir],
    },
  });
};

export default AgentSkillsPlugin;
