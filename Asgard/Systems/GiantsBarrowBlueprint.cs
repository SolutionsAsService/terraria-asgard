namespace Asgard.Systems
{
    /// <summary>The GiantsBarrow blueprint, drawn one character per tile and run-length encoded (generated from content/structures.json by shadw-mod; do not edit).
    /// 56 wide, 26 tall, the ground at row 0.</summary>
    public static class GiantsBarrowBlueprint
    {
        public const int Width = 56;
        public const int Height = 26;
        public const int GroundRow = 0;

        public static readonly string[] Rows = new string[]
        {
            "L2.2L52",
            "L1.4L1.17T1.6L1.12T1.4T1.6L1",
            "L1.4L1.24L1.24L1",
            "L1.4L1.1C1c1.21L1.24L1",
            "L1.4L1.1c2.3K2.13K2.1L1.21K2.1L1",
            "L1p4L6p4L11p4L1p4L16p4L1",
            "L1.4L1.7T1.1L1.24L1.2T1.6L1.4L1",
            "L1.4L1.9L1.24L1.9L1.4L1",
            "L1.4L1.9L1.21C1c1.1L1.9L1.4L1",
            "L1.1K2.1L1.9L1.1K2.18c2.1L1.6K2.1L1.4L1",
            "L1p4L1p4L6p4L1.14L6p4L1p4L1p4L1",
            "L1.2T1.1L1.7T1.1L1.29L1.4L1.2T1.1L1",
            "L1.4L1.9L1.29L1.4L1.4L1",
            "L1.4L1.9L1.29L1.4L1.4L1",
            "L1.4L1.9L1.1K2.26L1.4L1.4L1",
            "L1p4L6p4L6.14L11p4L1p4L1",
            "L1.12T1.1L1.2T1.4L1.4L1.21L1.2T1.1L1",
            "L1.14L1.7L1.4L1.21L1.4L1",
            "L1.14L1.7L1.4L1.21L1.4L1",
            "L1.6K2.6L1.7L1.4L1.21L1.4L1",
            "L16p4L11p4L16p4L1",
            "L1.32T1.9T1.4T1.6L1",
            "L1.54L1",
            "L1.1C1c1.51L1",
            "L1.1c2.51L1",
            "H56"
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
