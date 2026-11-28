package words

import "testing"

func TestReverse(t *testing.T) {
	if got := Reverse("a b"); got != "b a" {
		t.Errorf("Reverse() = %q", got)
	}
}
