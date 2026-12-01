//
//  N+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias NCoreDataPropertiesSet = NSSet

extension N {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<N> {
        return NSFetchRequest<N>(entityName: "N")
    }

    @NSManaged public var next: N?
    @NSManaged public var kids: NSOrderedSet?

}

// MARK: Generated accessors for kids
extension N {

    @objc(insertObject:inKidsAtIndex:)
    @NSManaged public func insertIntoKids(_ value: N, at idx: Int)

    @objc(removeObjectFromKidsAtIndex:)
    @NSManaged public func removeFromKids(at idx: Int)

    @objc(insertKids:atIndexes:)
    @NSManaged public func insertIntoKids(_ values: [N], at indexes: NSIndexSet)

    @objc(removeKidsAtIndexes:)
    @NSManaged public func removeFromKids(at indexes: NSIndexSet)

    @objc(replaceObjectInKidsAtIndex:withObject:)
    @NSManaged public func replaceKids(at idx: Int, with value: N)

    @objc(replaceKidsAtIndexes:withKids:)
    @NSManaged public func replaceKids(at indexes: NSIndexSet, with values: [N])

    @objc(addKidsObject:)
    @NSManaged public func addToKids(_ value: N)

    @objc(removeKidsObject:)
    @NSManaged public func removeFromKids(_ value: N)

    @objc(addKids:)
    @NSManaged public func addToKids(_ values: NSOrderedSet)

    @objc(removeKids:)
    @NSManaged public func removeFromKids(_ values: NSOrderedSet)

}

extension N : Identifiable {

}
