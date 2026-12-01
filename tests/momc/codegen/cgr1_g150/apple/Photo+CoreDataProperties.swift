//
//  Photo+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias PhotoCoreDataPropertiesSet = NSSet

extension Photo {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Photo> {
        return NSFetchRequest<Photo>(entityName: "Photo")
    }

    @NSManaged public var owner3: URL?
    @NSManaged public var count3: String?
    @NSManaged public var gamma8: NSOrderedSet?
    @NSManaged public var gamma: NSSet?

}

// MARK: Generated accessors for gamma8
extension Photo {

    @objc(insertObject:inGamma8AtIndex:)
    @NSManaged public func insertIntoGamma8(_ value: Thing, at idx: Int)

    @objc(removeObjectFromGamma8AtIndex:)
    @NSManaged public func removeFromGamma8(at idx: Int)

    @objc(insertGamma8:atIndexes:)
    @NSManaged public func insertIntoGamma8(_ values: [Thing], at indexes: NSIndexSet)

    @objc(removeGamma8AtIndexes:)
    @NSManaged public func removeFromGamma8(at indexes: NSIndexSet)

    @objc(replaceObjectInGamma8AtIndex:withObject:)
    @NSManaged public func replaceGamma8(at idx: Int, with value: Thing)

    @objc(replaceGamma8AtIndexes:withGamma8:)
    @NSManaged public func replaceGamma8(at indexes: NSIndexSet, with values: [Thing])

    @objc(addGamma8Object:)
    @NSManaged public func addToGamma8(_ value: Thing)

    @objc(removeGamma8Object:)
    @NSManaged public func removeFromGamma8(_ value: Thing)

    @objc(addGamma8:)
    @NSManaged public func addToGamma8(_ values: NSOrderedSet)

    @objc(removeGamma8:)
    @NSManaged public func removeFromGamma8(_ values: NSOrderedSet)

}

// MARK: Generated accessors for gamma
extension Photo {

    @objc(addGammaObject:)
    @NSManaged public func addToGamma(_ value: Thing)

    @objc(removeGammaObject:)
    @NSManaged public func removeFromGamma(_ value: Thing)

    @objc(addGamma:)
    @NSManaged public func addToGamma(_ values: NSSet)

    @objc(removeGamma:)
    @NSManaged public func removeFromGamma(_ values: NSSet)

}

extension Photo : Identifiable {

}
