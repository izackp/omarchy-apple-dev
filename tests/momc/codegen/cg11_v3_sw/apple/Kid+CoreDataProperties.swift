//
//  Kid+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias KidCoreDataPropertiesSet = NSSet

extension Kid {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Kid> {
        return NSFetchRequest<Kid>(entityName: "Kid")
    }

    @NSManaged public var s: String?
    @NSManaged public var so: String?
    @NSManaged public var i16: Int16
    @NSManaged public var i32: NSNumber?
    @NSManaged public var i64: Int64
    @NSManaged public var f: Float
    @NSManaged public var d: Double
    @NSManaged public var b: Bool
    @NSManaged public var bn: Bool
    @NSManaged public var dec: NSDecimalNumber?
    @NSManaged public var dat: NSDate?
    @NSManaged public var bin: NSData?
    @NSManaged public var url: URL?
    @NSManaged public var tr: NSObject?
    @NSManaged public var tr2: [String]?
    @NSManaged public var tr3: UIColor?
    @NSManaged public var tr4: NSArray?
    @NSManaged public var Cap: String?
    @NSManaged public var URL: String?
    @NSManaged public var x_y: String?
    @NSManaged public var class_: String?
    @NSManaged public var parent: Base?
    @NSManaged public var pets: NSSet?
    @NSManaged public var ordered: NSOrderedSet?
    @NSManaged public var reqmany: NSSet?
    @NSManaged public var cat: Cat?
    @NSManaged public var man: Man?

}

// MARK: Generated accessors for pets
extension Kid {

    @objc(addPetsObject:)
    @NSManaged public func addToPets(_ value: Pet)

    @objc(removePetsObject:)
    @NSManaged public func removeFromPets(_ value: Pet)

    @objc(addPets:)
    @NSManaged public func addToPets(_ values: NSSet)

    @objc(removePets:)
    @NSManaged public func removeFromPets(_ values: NSSet)

}

// MARK: Generated accessors for ordered
extension Kid {

    @objc(insertObject:inOrderedAtIndex:)
    @NSManaged public func insertIntoOrdered(_ value: Pet, at idx: Int)

    @objc(removeObjectFromOrderedAtIndex:)
    @NSManaged public func removeFromOrdered(at idx: Int)

    @objc(insertOrdered:atIndexes:)
    @NSManaged public func insertIntoOrdered(_ values: [Pet], at indexes: NSIndexSet)

    @objc(removeOrderedAtIndexes:)
    @NSManaged public func removeFromOrdered(at indexes: NSIndexSet)

    @objc(replaceObjectInOrderedAtIndex:withObject:)
    @NSManaged public func replaceOrdered(at idx: Int, with value: Pet)

    @objc(replaceOrderedAtIndexes:withOrdered:)
    @NSManaged public func replaceOrdered(at indexes: NSIndexSet, with values: [Pet])

    @objc(addOrderedObject:)
    @NSManaged public func addToOrdered(_ value: Pet)

    @objc(removeOrderedObject:)
    @NSManaged public func removeFromOrdered(_ value: Pet)

    @objc(addOrdered:)
    @NSManaged public func addToOrdered(_ values: NSOrderedSet)

    @objc(removeOrdered:)
    @NSManaged public func removeFromOrdered(_ values: NSOrderedSet)

}

// MARK: Generated accessors for reqmany
extension Kid {

    @objc(addReqmanyObject:)
    @NSManaged public func addToReqmany(_ value: Pet)

    @objc(removeReqmanyObject:)
    @NSManaged public func removeFromReqmany(_ value: Pet)

    @objc(addReqmany:)
    @NSManaged public func addToReqmany(_ values: NSSet)

    @objc(removeReqmany:)
    @NSManaged public func removeFromReqmany(_ values: NSSet)

}
