const fs = require("fs");
const path = require("path");

function processFiles(dir, callback) {
  fs.readdir(dir, (err, files) => {
    if (err) return callback(err);
    const results = [];
    let pending = files.length;
    if (!pending) return callback(null, results);

    files.forEach((file) => {
      fs.stat(path.join(dir, file), (err, stat) => {
        if (err) return callback(err);
        if (stat.isFile()) {
          fs.readFile(path.join(dir, file), "utf8", (err, data) => {
            if (err) return callback(err);
            results.push({ file, size: stat.size, lines: data.split("\n").length });
            if (!--pending) callback(null, results);
          });
        } else {
          if (!--pending) callback(null, results);
        }
      });
    });
  });
}

module.exports = { processFiles };
