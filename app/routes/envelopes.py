from flask import Blueprint,request,jsonify

envelopes = [{"id": 1, "name": "Food", "balance": 500},
  {"id": 2, "name": "Rent", "balance": 1200}]

envelopes_bp = Blueprint('envelopes', __name__) 

@envelopes_bp.route("/envelopes", methods=["GET"])
def get_envelopes():
    return jsonify(envelopes)

@envelopes_bp.route("/envelopes/<int:envelope_id>",methods=['GET'])
def get_by_id(envelope_id):
    for data in envelopes:
        if data["id"] == envelope_id:
            return jsonify(data), 200
    
    return jsonify({"error":"id was not found in list"}), 400
    

@envelopes_bp.route("/envelopes", methods=["POST"])
def create_envelope():
    data = request.get_json()
    if data == None:
        return jsonify({"error": "Invalid JSON data"}), 400
    
    if "name" not in data:
        return jsonify({"error": "Name is required"}), 400
    if "balance" not in data:
        data["balance"] = 0
    new_envelope = {
        "id": len(envelopes) + 1,
        "name": data["name"],
        "balance": data["balance"]
    }
    
    envelopes.append(new_envelope)
    return jsonify(new_envelope), 201

@envelopes_bp.route("/envelopes/<int:envelope_id>",methods=['DELETE'])
def delete_envelope(envelope_id):

    for data in envelopes:
        if data['id'] == envelope_id:
            envelopes.remove(data)
            return jsonify({"message": str(envelope_id) + " was removed from list"}), 200

    return jsonify({"error":"id was not found in list"}), 400

@envelopes_bp.route("/envelopes/<int:envelope_id>",methods=["PATCH"])
def update_envelope(envelope_id):
    data = request.get_json()
    if data == None:
        return jsonify({"error":"No data to update"}), 404
    
    for x in envelopes:
        if x["id"] == envelope_id:
            if "name" in data:
                x["name"] = data["name"]
            if "balance" in data:
                 x["balance"] = data["balance"]
            return jsonify({"message": str(envelope_id) + " was updated"}), 200
        
    return jsonify({"error":"id was not found in list"}), 404

