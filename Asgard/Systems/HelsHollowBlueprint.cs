namespace Asgard.Systems
{
    /// <summary>The HelsHollow blueprint, drawn one character per tile and run-length encoded (generated from content/structures.json by shadw-mod; do not edit).
    /// 66 wide, 31 tall, the ground at row 0.</summary>
    public static class HelsHollowBlueprint
    {
        public const int Width = 66;
        public const int Height = 31;
        public const int GroundRow = 0;

        public static readonly string[] Rows = new string[]
        {
            "L2.2L62",
            "L1.4L1.7T1.16L1.12T1.9T1.1L1.7T1.1L1",
            "L1.4L1.24L1.24L1.9L1",
            "L1.4L1.24L1.1C1c1.21L1.1C1c1.6L1",
            "L1.4L1.11K2.11L1.1c2.21L1.1c2.6L1",
            "L1p4L1p4L11p4L1p4L11p4L6p4L6p4L1",
            "L1.4L1.14L1.4L1.7T1.1L1.9L1.9L1.7T1.1L1",
            "L1.4L1.14L1.4L1.9L1.9L1.9L1.9L1",
            "L1.4L1.11C1c1.1L1.4L1.9L1.9L1.9L1.9L1",
            "L1.4L1.11c2.1L1.4L1.9L1.9L1.1K2.3K2.1L1.1K2.6L1",
            "L1p4L1p4L11p4L6p4L1p4L6p4L6p4L1p4L1",
            "L1.4L1.4L1.7T1.1L1.4L1.14L1.4L1.2T1.11L1.4L1",
            "L1.4L1.4L1.9L1.4L1.14L1.4L1.14L1.4L1",
            "L1.4L1.1C1c1.1L1.9L1.4L1.14L1.1C1c1.1L1.14L1.4L1",
            "L1.4L1.1c2.1L1.9L1.4L1.14L1.1c2.1L1.11K2.1L1.4L1",
            "L1p4L6p4L1p4L1p4L1.14L1p4L16p4L1",
            "L1.14L1.2T1.1L1.19L1.4L1.2T1.16L1",
            "L1.14L1.4L1.19L1.4L1.19L1",
            "L1.14L1.4L1.19L1.4L1.19L1",
            "L1.1K2.11L1.4L1.19L1.4L1.16K2.1L1",
            "L16p4L6.14L1p4L1p4L16",
            "L1.2T1.11L1.2T1.1L1.7L1.4L1.11L1.4L1.14L1",
            "L1.14L1.4L1.7L1.4L1.11L1.4L1.14L1",
            "L1.11C1c1.1L1.4L1.7L1.4L1.11L1.4L1.1C1c1.11L1",
            "L1.11c2.1L1.4L1.7L1.4L1.11L1.4L1.1c2.11L1",
            "L1p4L11p4L1p4L6p4L11p4L11p4L1",
            "L1.22T1.1L1.7T1.31L1",
            "L1.24L1.39L1",
            "L1.24L1.1C1c1.36L1",
            "L1.24L1.1c2.13K2.21L1",
            "H66"
        };

        /// <summary>Row r as one character per tile.</summary>
        public static string Decode(int r)
        {
            string s = Rows[r];
            var sb = new System.Text.StringBuilder();
            int i = 0;
            while (i < s.Length)
            {
                char c = s[i++];
                int n = 0;
                while (i < s.Length && char.IsDigit(s[i]))
                {
                    n = n * 10 + (s[i++] - '0');
                }
                sb.Append(c, n);
            }
            return sb.ToString();
        }
    }
}
