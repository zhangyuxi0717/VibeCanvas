const backend=process.env.BACKEND_URL||'http://127.0.0.1:3006';export default {async rewrites(){return ['/api/:path*','/healthz','/readyz'].map(source=>({source,destination:backend+source}))}};
