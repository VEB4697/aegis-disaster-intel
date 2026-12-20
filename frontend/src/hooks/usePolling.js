import { useEffect, useState } from "react";
export default function usePolling(fn, ms = 3000) {
  const [data, setData] = useState([]);
  const [error, setError] = useState(null);
  useEffect(() => {
    let alive = true;
    const tick = () => fn().then((d) => alive && (setData(d), setError(null))).catch((e) => alive && setError(e.message));
    tick();
    const id = setInterval(tick, ms);
    return () => { alive = false; clearInterval(id); };
  }, [fn, ms]);
  return { data, error };
}
