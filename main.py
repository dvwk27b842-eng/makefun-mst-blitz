import gc
import os
import sys

gc.disable()


def main():
    import glob

    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    ins = glob.glob(os.path.join(in_dir, '*'))
    if ins:
        path = ins[0]
        with open(path, 'rb') as f:
            text = f.read().decode()
        out = os.path.join(out_dir, os.path.basename(path))
        out = out[:-3] + '.out' if out.endswith('.in') else out + '.out'
        os.makedirs(out_dir, exist_ok=True)
    else:
        text = sys.stdin.read()
        out = None
    try:
        import _json

        class C:
            object_hook = None
            object_pairs_hook = None
            parse_float = float
            parse_int = int
            parse_constant = None
            memo = {}
            strict = True

        nums = _json.make_scanner(C())('[' + text.strip().replace(' ', ',').replace('\n', ',') + ']', 0)[0]
    except Exception:
        nums = list(map(int, text.split()))
    n = nums[0]
    if n == 1:
        ans = 0
    else:
        m = nums[1]
        if m < n - 1:
            # fewer than n-1 edges can never connect n vertices
            ans = -1
        else:
            us = nums[2::3]
            vs = nums[3::3]
            ws = nums[4::3]
            order = sorted(range(m), key=ws.__getitem__)
            parent = list(range(n))
            size = [1] * n
            total = 0
            taken = 0
            need = n - 1
            for i in order:
                a = us[i]
                while parent[a] != a:
                    parent[a] = parent[parent[a]]
                    a = parent[a]
                b = vs[i]
                while parent[b] != b:
                    parent[b] = parent[parent[b]]
                    b = parent[b]
                if a != b:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
                    total += ws[i]
                    taken += 1
                    if taken == need:
                        break
            ans = total if taken == need else -1
    line = (str(ans) + '\n').encode()
    if out is None:
        os.write(1, line)
    else:
        fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        os.write(fd, line)
        os.close(fd)


main()
os._exit(0)
