//
//  My Space+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias My SpaceCoreDataPropertiesSet = NSSet

extension My Space {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<My Space> {
        return NSFetchRequest<My Space>(entityName: "My Space")
    }

    @NSManaged public var a: String?

}

extension My Space : Identifiable {

}
