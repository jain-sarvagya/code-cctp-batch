const http=require('http');
const url=require('url');

const myurl="http://localhost:3000/product?id=10&name=victus";

const parsedurl=url.parse(myurl);

console.log(parsedurl.host);