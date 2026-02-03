const express = require('express');
const redis = require('redis');
const app = express();
const port = 3000;

const client = redis.createClient({
    url: `redis://${process.env.REDIS_HOST || '127.0.0.1'}:6379`
});

client.connect().catch(console.error);

app.get('/', async (req, res) => {
    try {
        const views = await client.incr('views');
        res.send(`Hello! View count: ${views}`);
    } catch (e) {
        res.send(`Error connecting to Redis: ${e.message}`);
    }
});

app.listen(port, () => {
    console.log(`App listening at http://localhost:${port}`);
});
