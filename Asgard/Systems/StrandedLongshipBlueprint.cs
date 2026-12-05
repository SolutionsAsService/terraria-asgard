namespace Asgard.Systems
{
    /// <summary>The StrandedLongship blueprint, drawn one character per tile and run-length encoded (generated from content/structures.json by shadw-mod; do not edit).
    /// 60 wide, 27 tall, the ground at row 24.</summary>
    public static class StrandedLongshipBlueprint
    {
        public const int Width = 60;
        public const int Height = 27;
        public const int GroundRow = 24;

        public static readonly string[] Rows = new string[]
        {
            " 60",
            " 60",
            " 29B2 29",
            " 20B20 20",
            " 22L1H2L2H2L2H2L2H2L1 22",
            " 22L1H2L2H2L2H2L2H2L1 22",
            " 22L1H2L2H2L2H2L2H2L1 22",
            " 22L1H2L2H2L2H2L2H2L1 22",
            " 22L1H2L2H2L2H2L2H2L1 19G3",
            " 22L1H2L2H2L2H2L2H2L1 18B4",
            " 22L1H2L2H2L2H2L2H2L1 18B4",
            "G3 19L1H2L2H2L2H2L2H2L1 18B4",
            "G3 19L1H2L2H2L2H2L2H2L1 16B5 1",
            " 1B4 17L1H2L2H2L2H2L2H2L1 16B5 1",
            " 1B4 17L1H2L2H2L2H2L2H2L1 16B5 1",
            " 1B4 24B2 23B5 1",
            " 1B4 3G2 2G2 2G2 2G2 2G2 2G1B2 1G2 2G2 2G2 2G2 2G2 4B5 1",
            " 1B4 3G2 2G2 2G2 2G2 2G2 2G1B2 1G2 2G2 2G2 2G2 2G2 4B5 1",
            " 3B9.37B9 2",
            " 4B8.4T1.27T1.4B8 3",
            " 5B1H6.37H6B1 4",
            " 7B5.5C1c1.14C1c1.6C1c1.6B5 6",
            " 10B1H1.5c2.14c2.6c2.6H1B1 9",
            " 12B37 11",
            " 8B45 7",
            " 8B45 7",
            " 60"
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
