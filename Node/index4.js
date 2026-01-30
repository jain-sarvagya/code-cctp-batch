const http=require("http");
const server=http.createServer((req,res)=>{
    if(req.url==="/"){
        res.end("welcome to our home page");
    }
    else if(req.url==="/about"){
        res.end("here is our short history");
    }
    else if(req.url==="/contact"){
        res.end("contact us at: 123-456-7890");
    }
    else{
        res.writeHead(404,{"Content-Type":"text/html"});
        res.end(`
        <h1>404</h1>
        <p>page not found</p>
        <a href="/">back to home</a>
        `);
    }
});
server.listen(8000,()=>{
    console.log('server is running at address http://localhost:8000');
});
