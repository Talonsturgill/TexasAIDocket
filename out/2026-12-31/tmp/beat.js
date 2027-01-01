  /* one heartbeat per unit of t, -0.25 to 1: an illustrative heart tracing shape, not a recording of anyone */
  N.beat = function (t, st) { var x = t - Math.floor(t), g = function (c, w, a) { return a * Math.exp(-Math.pow((x - c) / w, 2)); }; return g(0.2, 0.028, 0.13) + g(0.345, 0.008, -0.1) + g(0.37, 0.011, 1) + g(0.397, 0.01, -0.24) + g(0.6, 0.05, 0.25) + (st || 0) * g(0.48, 0.07, 1); };
