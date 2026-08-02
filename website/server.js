const http = require("http");
const fs = require("fs");

const html = fs.readFileSync("index.html");
const css = fs.readFileSync("style.css");

const server = http.createServer((req, res) => {
    if (req.url === "/style.css") {
        res.writeHead(200, { "Content-Type": "text/css" });
        return res.end(css);
    }

    const podName = process.env.POD_NAME || "Unknown";

    let page = html.toString().replace("{{POD_NAME}}", podName);

    res.writeHead(200, { "Content-Type": "text/html" });
    res.end(page);
});

server.listen(80, () => {
    console.log("Server running on port 80");
});
