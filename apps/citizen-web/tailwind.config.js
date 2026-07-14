const sharedConfig = require("@loknet/config/tailwind.config.js");

module.exports = {
  ...sharedConfig,
  content: ["./src/**/*.{js,ts,jsx,tsx}", "../../packages/ui/src/**/*.{js,ts,jsx,tsx}"],
};
