export default function (query) {

	let split = query.split(" ")
	let join = split.join("+")
	console.log(join)

	return join
}